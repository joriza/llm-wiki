import { PageLayout, SharedLayout } from "./quartz/cfg"
import * as Component from "./quartz/components"

// Opciones del Explorer (T75): renombrado en pantalla y orden por tipo de grupo.
// Opciones nativas verificadas contra site/quartz/components/Explorer.tsx (Options):
// folderDefaultState: "collapsed" | "open"; mapFn(node) => void; sortFn(a, b) => number.
// IMPORTANTE: mapFn y sortFn se serializan con toString() y se re-evalúan en el
// navegador (explorer.inline.ts), por lo que NO pueden cerrarse sobre variables
// externas: las tablas van inline dentro de cada función.
// Las claves son slugs publicados: sync-content.mjs copia wiki/<x> → content/<x>
// (sin prefijo wiki/), así que los grupos quedan en la raíz del árbol del Explorer.
const explorerOpts: Parameters<typeof Component.Explorer>[0] = {
  folderDefaultState: "collapsed",
  mapFn: (node) => {
    const humanTitles: Record<string, string> = {
      // Grupos de primer nivel
      "hubs/index": "Hubs temáticos",
      "entidades/index": "Entidades",
      "mapas/index": "Mapas",
      "wl/index": "WL (estación de ingesta)",
      // Dominios (título humano)
      "agentes-de-codigo/index": "Agentes de código",
      "argentina/index": "Argentina",
      "argentina/economia/index": "Argentina · Economía",
      "argentina/historia/index": "Argentina · Historia",
      "argentina/sociedad/index": "Argentina · Sociedad",
      "casa-calefaccion/index": "Casa y calefacción",
      "ciencia-y-naturaleza/index": "Ciencia y naturaleza",
      "ciencias-tierra/index": "Ciencias de la Tierra",
      "cocina/index": "Cocina",
      "construccion-y-vivienda/index": "Construcción y vivienda",
      "critica-tecnologica/index": "Crítica tecnológica",
      "desarrollo-personal/index": "Desarrollo personal",
      "educacion-ia/index": "Educación e IA",
      "electromecanica/index": "Electromecánica",
      "electronica-practica/index": "Electrónica práctica",
      "estafas-y-consumidor/index": "Estafas y consumidor",
      "frontera-industria-ia/index": "Frontera e industria de la IA",
      "futuro-programacion/index": "Futuro de la programación",
      "general/index": "General",
      "historia-informatica/index": "Historia informática",
      "ia-critica-y-fronteras/index": "IA: crítica y fronteras",
      "ia-local/index": "IA local",
      "ia-media-generativa/index": "IA media generativa",
      "ia-uso-practico/index": "IA uso práctico",
      "informatica/index": "Informática",
      "informatica-teoria/index": "Informática teórica",
      "leds-y-pantallas/index": "LEDs y pantallas",
      "microcontroladores/index": "Microcontroladores",
      "naufragios-y-exploracion/index": "Naufragios y exploración",
      "python-practico/index": "Python práctico",
      "salud-fitness/index": "Salud y fitness",
      "self-hosting/index": "Self-hosting",
      "taller-y-materiales/index": "Taller y materiales",
    }
    const override = humanTitles[node.slug as string]
    if (override !== undefined) {
      node.displayName = override
    }
  },
  sortFn: (a, b) => {
    // Orden por tipo: hubs (0) → dominios alfabético (1) → entidades (2) → mapas (3) → resto (4).
    // Para empates se replica el orden por defecto de Quartz: carpetas primero, luego alfabético.
    // IMPORTANTE: sin funciones internas — explorer.inline.ts serializa con toString() y el
    // transpilador inyectaría __name(...) en funciones internas, que no existe en el navegador.
    const slugA = a.slug as string
    const slugB = b.slug as string
    const rankA =
      slugA === "hubs/index"
        ? 0
        : slugA === "entidades/index"
          ? 2
          : slugA === "mapas/index"
            ? 3
            : a.isFolder && /^[^/]+\/index$/.test(slugA)
              ? 1
              : 4
    const rankB =
      slugB === "hubs/index"
        ? 0
        : slugB === "entidades/index"
          ? 2
          : slugB === "mapas/index"
            ? 3
            : b.isFolder && /^[^/]+\/index$/.test(slugB)
              ? 1
              : 4
    if (rankA !== rankB) return rankA - rankB
    if (a.isFolder !== b.isFolder) return a.isFolder ? -1 : 1
    return a.displayName.localeCompare(b.displayName, undefined, {
      numeric: true,
      sensitivity: "base",
    })
  },
}

// components shared across all pages
export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [Component.BusquedaLink()],
  afterBody: [],
  footer: Component.FooterCustom(),
}

// components for pages that display a single page (e.g. a single note)
export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    Component.ConditionalRender({
      component: Component.Breadcrumbs(),
      condition: (page) => page.fileData.slug !== "index",
    }),
    Component.ArticleTitle(),
    Component.ContentMeta(),
    Component.TagList(),
  ],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
        { Component: Component.ReaderMode() },
      ],
    }),
    Component.Explorer(explorerOpts),
  ],
  right: [
    // T77: grafo local re-habilitado con toggle manual (L44: antecedente GPU
    // — desactivado por defecto, el usuario debe hacer click para montar la
    // simulación). Sin grafo global (~1905 páginas).
    Component.Graph(),
    Component.DesktopOnly(Component.TableOfContents()),
    Component.Backlinks(),
  ],
}

// components for pages that display lists of pages  (e.g. tags or folders)
export const defaultListPageLayout: PageLayout = {
  beforeBody: [Component.Breadcrumbs(), Component.ArticleTitle(), Component.ContentMeta()],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
      ],
    }),
    Component.Explorer(explorerOpts),
  ],
  right: [
    // Backlinks también en páginas de lista (folder/tag): mismo componente que
    // defaultContentPageLayout (firma verificada en Backlinks.tsx: opts?: Partial<BacklinksOptions>,
    // única opción hideWhenEmpty, default true — se oculta solo si no hay enlaces entrantes).
    Component.Backlinks(),
  ],
}
