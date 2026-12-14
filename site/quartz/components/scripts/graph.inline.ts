import type { ContentDetails } from "../../plugins/emitters/contentIndex"
import {
  SimulationNodeDatum,
  SimulationLinkDatum,
  Simulation,
  forceSimulation,
  forceManyBody,
  forceCenter,
  forceLink,
  forceCollide,
  forceRadial,
  zoomIdentity,
  select,
  drag,
  zoom,
} from "d3"
import { registerEscapeHandler, removeAllChildren } from "./util"
import { FullSlug, SimpleSlug, getFullSlug, resolveRelative, simplifySlug } from "../../util/path"
import { D3Config } from "../Graph"

// T77-b: renderer 100% CPU — SVG DOM (círculos, líneas, textos) en lugar de
// PIXI/WebGPU. Sin Application, sin canvas, sin contexto GPU: el render es
// pura manipulación del DOM y la simulación sigue siendo d3-force.

type NodeData = {
  id: SimpleSlug
  text: string
  tags: string[]
} & SimulationNodeDatum

type SimpleLinkData = {
  source: SimpleSlug
  target: SimpleSlug
}

type LinkData = {
  source: NodeData
  target: NodeData
} & SimulationLinkDatum<NodeData>

type NodeRenderData = {
  simulationData: NodeData
  circle: SVGCircleElement
  label: SVGTextElement
  color: string
  active: boolean
}

type LinkRenderData = {
  simulationData: LinkData
  line: SVGLineElement
  color: string
  active: boolean
}

const localStorageKey = "graph-visited"
function getVisited(): Set<SimpleSlug> {
  return new Set(JSON.parse(localStorage.getItem(localStorageKey) ?? "[]"))
}

function addToVisited(slug: SimpleSlug) {
  const visited = getVisited()
  visited.add(slug)
  localStorage.setItem(localStorageKey, JSON.stringify([...visited]))
}

const SVG_NS = "http://www.w3.org/2000/svg"
function svgEl<K extends keyof SVGElementTagNameMap>(tag: K): SVGElementTagNameMap[K] {
  return document.createElementNS(SVG_NS, tag)
}

async function renderGraph(graph: HTMLElement, fullSlug: FullSlug) {
  const slug = simplifySlug(fullSlug)
  const visited = getVisited()
  removeAllChildren(graph)

  let {
    drag: enableDrag,
    zoom: enableZoom,
    depth,
    scale,
    repelForce,
    centerForce,
    linkDistance,
    fontSize,
    opacityScale,
    removeTags,
    showTags,
    focusOnHover,
    enableRadial,
  } = JSON.parse(graph.dataset["cfg"]!) as D3Config

  const data: Map<SimpleSlug, ContentDetails> = new Map(
    Object.entries<ContentDetails>(await fetchData).map(([k, v]) => [
      simplifySlug(k as FullSlug),
      v,
    ]),
  )
  const links: SimpleLinkData[] = []
  const tags: SimpleSlug[] = []
  const validLinks = new Set(data.keys())

  for (const [source, details] of data.entries()) {
    const outgoing = details.links ?? []

    for (const dest of outgoing) {
      if (validLinks.has(dest)) {
        links.push({ source: source, target: dest })
      }
    }

    if (showTags) {
      const localTags = details.tags
        .filter((tag) => !removeTags.includes(tag))
        .map((tag) => simplifySlug(("tags/" + tag) as FullSlug))

      tags.push(...localTags.filter((tag) => !tags.includes(tag)))

      for (const tag of localTags) {
        links.push({ source: source, target: tag })
      }
    }
  }

  const neighbourhood = new Set<SimpleSlug>()
  const wl: (SimpleSlug | "__SENTINEL")[] = [slug, "__SENTINEL"]
  if (depth >= 0) {
    while (depth >= 0 && wl.length > 0) {
      // compute neighbours
      const cur = wl.shift()!
      if (cur === "__SENTINEL") {
        depth--
        wl.push("__SENTINEL")
      } else {
        neighbourhood.add(cur)
        const outgoing = links.filter((l) => l.source === cur)
        const incoming = links.filter((l) => l.target === cur)
        wl.push(...outgoing.map((l) => l.target), ...incoming.map((l) => l.source))
      }
    }
  } else {
    validLinks.forEach((id) => neighbourhood.add(id))
    if (showTags) tags.forEach((tag) => neighbourhood.add(tag))
  }

  const nodes = [...neighbourhood].map((url) => {
    const text = url.startsWith("tags/") ? "#" + url.substring(5) : (data.get(url)?.title ?? url)
    return {
      id: url,
      text,
      tags: data.get(url)?.tags ?? [],
    }
  })
  const graphData: { nodes: NodeData[]; links: LinkData[] } = {
    nodes,
    links: links
      .filter((l) => neighbourhood.has(l.source) && neighbourhood.has(l.target))
      .map((l) => ({
        source: nodes.find((n) => n.id === l.source)!,
        target: nodes.find((n) => n.id === l.target)!,
      })),
  }

  const width = graph.offsetWidth
  const height = Math.max(graph.offsetHeight, 250)

  // simulación d3-force pura (CPU); el render se hace sobre elementos SVG
  const simulation: Simulation<NodeData, LinkData> = forceSimulation<NodeData>(graphData.nodes)
    .force("charge", forceManyBody().strength(-100 * repelForce))
    .force("center", forceCenter().strength(centerForce))
    .force("link", forceLink(graphData.links).distance(linkDistance))
    .force("collide", forceCollide<NodeData>((n) => nodeRadius(n)).iterations(3))

  const radius = (Math.min(width, height) / 2) * 0.8
  if (enableRadial) simulation.force("radial", forceRadial(radius).strength(0.2))

  // precompute style prop strings (SVG usa los valores resueltos, igual que pixi)
  const cssVars = [
    "--secondary",
    "--tertiary",
    "--gray",
    "--light",
    "--lightgray",
    "--dark",
    "--darkgray",
    "--bodyFont",
  ] as const
  const computedStyleMap = cssVars.reduce(
    (acc, key) => {
      acc[key] = getComputedStyle(document.documentElement).getPropertyValue(key)
      return acc
    },
    {} as Record<(typeof cssVars)[number], string>,
  )

  // calculate color
  const color = (d: NodeData) => {
    const isCurrent = d.id === slug
    if (isCurrent) {
      return computedStyleMap["--secondary"]
    } else if (visited.has(d.id) || d.id.startsWith("tags/")) {
      return computedStyleMap["--tertiary"]
    } else {
      return computedStyleMap["--gray"]
    }
  }

  function nodeRadius(d: NodeData) {
    const numLinks = graphData.links.filter(
      (l) => l.source.id === d.id || l.target.id === d.id,
    ).length
    return 2 + Math.sqrt(numLinks)
  }

  let hoveredNodeId: string | null = null
  let hoveredNeighbours: Set<string> = new Set()
  const linkRenderData: LinkRenderData[] = []
  const nodeRenderData: NodeRenderData[] = []

  function updateHoverInfo(newHoveredId: string | null) {
    hoveredNodeId = newHoveredId

    if (newHoveredId === null) {
      hoveredNeighbours = new Set()
      for (const n of nodeRenderData) {
        n.active = false
      }

      for (const l of linkRenderData) {
        l.active = false
      }
    } else {
      hoveredNeighbours = new Set()
      for (const l of linkRenderData) {
        const linkData = l.simulationData
        if (linkData.source.id === newHoveredId || linkData.target.id === newHoveredId) {
          hoveredNeighbours.add(linkData.source.id)
          hoveredNeighbours.add(linkData.target.id)
        }

        l.active = linkData.source.id === newHoveredId || linkData.target.id === newHoveredId
      }

      for (const n of nodeRenderData) {
        n.active = hoveredNeighbours.has(n.simulationData.id)
      }
    }
  }

  let dragStartTime = 0
  let dragging = false

  function applyHoverStyles() {
    for (const l of linkRenderData) {
      const alpha = hoveredNodeId ? (l.active ? 1 : 0.2) : 1
      l.color = l.active ? computedStyleMap["--gray"] : computedStyleMap["--lightgray"]
      l.line.setAttribute("stroke", l.color)
      l.line.setAttribute("stroke-opacity", `${alpha}`)
    }

    const defaultLabelScale = 1 / scale
    for (const n of nodeRenderData) {
      const nodeId = n.simulationData.id
      let alpha = 1
      if (hoveredNodeId !== null && focusOnHover) {
        alpha = n.active ? 1 : 0.2
      }
      n.circle.setAttribute("fill-opacity", `${alpha}`)
      const activeScale = nodeId === hoveredNodeId ? defaultLabelScale * 1.1 : defaultLabelScale
      const baseLabelOpacity = Number(n.label.dataset["baseOpacity"] ?? 0)
      n.label.setAttribute("fill-opacity", `${nodeId === hoveredNodeId ? 1 : baseLabelOpacity}`)
      n.label.setAttribute("font-size", `${fontSize * 15 * activeScale}`)
    }
  }

  // estructura SVG: raíz transformable por zoom + capas links / labels / nodos
  const svg = svgEl("svg")
  svg.setAttribute("width", `${width}`)
  svg.setAttribute("height", `${height}`)
  svg.setAttribute("viewBox", `0 0 ${width} ${height}`)
  svg.style.width = "100%"
  svg.style.maxWidth = "100%"

  const root = svgEl("g")
  const linkContainer = svgEl("g")
  const nodesContainer = svgEl("g")
  const labelsContainer = svgEl("g")
  root.appendChild(linkContainer)
  root.appendChild(nodesContainer)
  root.appendChild(labelsContainer)
  svg.appendChild(root)
  graph.appendChild(svg)

  for (const n of graphData.nodes) {
    const nodeId = n.id
    const isTagNode = nodeId.startsWith("tags/")

    // label primero (bajo el círculo en el DOM, pero en capa superior por orden de grupos)
    const label = svgEl("text") as SVGTextElement
    label.textContent = n.text
    label.setAttribute("text-anchor", "middle")
    label.setAttribute("fill", computedStyleMap["--dark"])
    label.setAttribute("font-family", computedStyleMap["--bodyFont"])
    label.setAttribute("fill-opacity", "0")
    label.dataset["baseOpacity"] = "0"

    const circle = svgEl("circle") as SVGCircleElement
    circle.setAttribute("r", `${nodeRadius(n)}`)
    circle.setAttribute("fill", isTagNode ? computedStyleMap["--light"] : color(n))
    circle.style.cursor = "pointer"
    if (isTagNode) {
      circle.setAttribute("stroke", computedStyleMap["--tertiary"])
      circle.setAttribute("stroke-width", "2")
    }

    circle.addEventListener("pointerover", () => {
      if (!dragging) {
        updateHoverInfo(nodeId)
        applyHoverStyles()
      }
    })
    circle.addEventListener("pointerleave", () => {
      if (!dragging) {
        updateHoverInfo(null)
        applyHoverStyles()
      }
    })

    nodesContainer.appendChild(circle)
    labelsContainer.appendChild(label)

    nodeRenderData.push({
      simulationData: n,
      circle,
      label,
      color: color(n),
      active: false,
    })
  }

  for (const l of graphData.links) {
    const line = svgEl("line") as SVGLineElement
    line.setAttribute("stroke", computedStyleMap["--lightgray"])
    line.setAttribute("stroke-width", "1")
    line.setAttribute("stroke-opacity", "1")
    linkContainer.appendChild(line)

    linkRenderData.push({
      simulationData: l,
      line,
      color: computedStyleMap["--lightgray"],
      active: false,
    })
  }

  let currentTransform = zoomIdentity
  if (enableDrag) {
    select<SVGSVGElement, NodeData | undefined>(svg).call(
      drag<SVGSVGElement, NodeData | undefined>()
        .container(() => svg)
        .subject(() => graphData.nodes.find((n) => n.id === hoveredNodeId))
        .on("start", function dragstarted(event) {
          if (!event.active) simulation.alphaTarget(1).restart()
          event.subject.fx = event.subject.x
          event.subject.fy = event.subject.y
          event.subject.__initialDragPos = {
            x: event.subject.x,
            y: event.subject.y,
            fx: event.subject.fx,
            fy: event.subject.fy,
          }
          dragStartTime = Date.now()
          dragging = true
        })
        .on("drag", function dragged(event) {
          const initPos = event.subject.__initialDragPos
          event.subject.fx = initPos.x + (event.x - initPos.x) / currentTransform.k
          event.subject.fy = initPos.y + (event.y - initPos.y) / currentTransform.k
        })
        .on("end", function dragended(event) {
          if (!event.active) simulation.alphaTarget(0)
          event.subject.fx = null
          event.subject.fy = null
          dragging = false

          // if the time between mousedown and mouseup is short, we consider it a click
          if (Date.now() - dragStartTime < 500) {
            const node = event.subject as NodeData
            const targ = resolveRelative(fullSlug, node.id)
            window.spaNavigate(new URL(targ, window.location.toString()))
          }
        }),
    )
  } else {
    for (const node of nodeRenderData) {
      node.circle.addEventListener("click", () => {
        if (dragging) return
        const targ = resolveRelative(fullSlug, node.simulationData.id)
        window.spaNavigate(new URL(targ, window.location.toString()))
      })
    }
  }

  if (enableZoom) {
    select<SVGSVGElement, NodeData>(svg).call(
      zoom<SVGSVGElement, NodeData>()
        .extent([
          [0, 0],
          [width, height],
        ])
        .scaleExtent([0.25, 4])
        .on("zoom", ({ transform }) => {
          currentTransform = transform
          root.setAttribute(
            "transform",
            `translate(${transform.x}, ${transform.y}) scale(${transform.k})`,
          )

          // zoom adjusts opacity of labels too
          const labelScale = transform.k * opacityScale
          let scaleOpacity = Math.max((labelScale - 1) / 3.75, 0)

          for (const n of nodeRenderData) {
            const baseOpacity = n.active || n.simulationData.id === hoveredNodeId ? 1 : scaleOpacity
            n.label.dataset["baseOpacity"] = `${baseOpacity}`
            n.label.setAttribute("fill-opacity", `${baseOpacity}`)
          }
        }),
    )
  }

  let stopAnimation = false
  function animate() {
    if (stopAnimation) return
    for (const n of nodeRenderData) {
      const { x, y } = n.simulationData
      if (!x || !y) continue
      const cx = x + width / 2
      const cy = y + height / 2
      n.circle.setAttribute("cx", `${cx}`)
      n.circle.setAttribute("cy", `${cy}`)
      n.label.setAttribute("x", `${cx}`)
      n.label.setAttribute("y", `${cy + nodeRadius(n.simulationData) + fontSize * 15}`)
    }

    for (const l of linkRenderData) {
      const linkData = l.simulationData
      l.line.setAttribute("x1", `${linkData.source.x! + width / 2}`)
      l.line.setAttribute("y1", `${linkData.source.y! + height / 2}`)
      l.line.setAttribute("x2", `${linkData.target.x! + width / 2}`)
      l.line.setAttribute("y2", `${linkData.target.y! + height / 2}`)
    }

    requestAnimationFrame(animate)
  }

  requestAnimationFrame(animate)
  return () => {
    stopAnimation = true
    removeAllChildren(graph)
  }
}

let localGraphCleanups: (() => void)[] = []
let globalGraphCleanups: (() => void)[] = []

function cleanupLocalGraphs() {
  for (const cleanup of localGraphCleanups) {
    cleanup()
  }
  localGraphCleanups = []
}

function cleanupGlobalGraphs() {
  for (const cleanup of globalGraphCleanups) {
    cleanup()
  }
  globalGraphCleanups = []
}

document.addEventListener("nav", async (e: CustomEventMap["nav"]) => {
  const slug = e.detail.url
  addToVisited(simplifySlug(slug))

  let localGraphStarted = false
  async function renderLocalGraph() {
    cleanupLocalGraphs()
    const localGraphContainers = document.getElementsByClassName("graph-container")
    for (const container of localGraphContainers) {
      localGraphCleanups.push(await renderGraph(container as HTMLElement, slug))
    }
  }

  // T77: el grafo local NO se monta al cargar la página — costo de simulación
  // cero por defecto (antecedente GPU del usuario, L44). Solo se monta la
  // simulación d3 (render SVG CPU-only, T77-b) cuando el usuario hace click en
  // el toggle. El toggle es por página: cada navegación vuelve a requerir el
  // click explícito.
  const graphToggles = document.getElementsByClassName("graph-toggle")
  Array.from(graphToggles).forEach((btn) => {
    const start = async () => {
      if (localGraphStarted) return
      localGraphStarted = true
      const outer = btn.nextElementSibling as HTMLElement | null
      if (outer && outer.classList.contains("graph-outer")) {
        outer.removeAttribute("hidden")
      }
      btn.parentElement?.removeChild(btn)
      await renderLocalGraph()
    }
    btn.addEventListener("click", start)
    window.addCleanup(() => btn.removeEventListener("click", start))
  })

  const handleThemeChange = () => {
    if (localGraphStarted) void renderLocalGraph()
  }

  document.addEventListener("themechange", handleThemeChange)
  window.addCleanup(() => {
    document.removeEventListener("themechange", handleThemeChange)
  })

  const containers = [...document.getElementsByClassName("global-graph-outer")] as HTMLElement[]
  async function renderGlobalGraph() {
    const slug = getFullSlug(window)
    for (const container of containers) {
      container.classList.add("active")
      const sidebar = container.closest(".sidebar") as HTMLElement
      if (sidebar) {
        sidebar.style.zIndex = "1"
      }

      const graphContainer = container.querySelector(".global-graph-container") as HTMLElement
      registerEscapeHandler(container, hideGlobalGraph)
      if (graphContainer) {
        globalGraphCleanups.push(await renderGraph(graphContainer, slug))
      }
    }
  }

  function hideGlobalGraph() {
    cleanupGlobalGraphs()
    for (const container of containers) {
      container.classList.remove("active")
      const sidebar = container.closest(".sidebar") as HTMLElement
      if (sidebar) {
        sidebar.style.zIndex = ""
      }
    }
  }

  async function shortcutHandler(e: HTMLElementEventMap["keydown"]) {
    if (e.key === "g" && (e.ctrlKey || e.metaKey) && !e.shiftKey) {
      e.preventDefault()
      const anyGlobalGraphOpen = containers.some((container) =>
        container.classList.contains("active"),
      )
      anyGlobalGraphOpen ? hideGlobalGraph() : renderGlobalGraph()
    }
  }

  const containerIcons = document.getElementsByClassName("global-graph-icon")
  Array.from(containerIcons).forEach((icon) => {
    icon.addEventListener("click", renderGlobalGraph)
    window.addCleanup(() => icon.removeEventListener("click", renderGlobalGraph))
  })

  document.addEventListener("keydown", shortcutHandler)
  window.addCleanup(() => {
    document.removeEventListener("keydown", shortcutHandler)
    cleanupLocalGraphs()
    cleanupGlobalGraphs()
  })
})
