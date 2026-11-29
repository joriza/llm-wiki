import { QuartzComponent, QuartzComponentConstructor } from "./types"
import styles from "./styles/busquedaLink.scss"

const BusquedaLink: QuartzComponent = () => {
  return (
    <a class="busqueda-link" href="/busqueda.html">
      🔎 Búsqueda
    </a>
  )
}

BusquedaLink.css = styles
export default (() => BusquedaLink) satisfies QuartzComponentConstructor
