import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import styles from "./styles/busquedaLink.scss"

const BusquedaLink: QuartzComponent = ({ cfg }: QuartzComponentProps) => {
  const prefijo = cfg.baseUrl ? `https://${cfg.baseUrl}/` : "/"
  return (
    <a class="busqueda-link" href={`${prefijo}busqueda.html`}>
      🔎 Búsqueda
    </a>
  )
}

BusquedaLink.css = styles
export default (() => BusquedaLink) satisfies QuartzComponentConstructor
