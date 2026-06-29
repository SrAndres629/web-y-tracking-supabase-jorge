
## 2025-06-29 - Añadir etiquetas ARIA y estados de foco a enlaces con iconos
**Learning:** En esta aplicación, los iconos sociales y botones de CTA a menudo carecen de atributos de accesibilidad. Usar `aria-label` en el elemento padre y `aria-hidden="true"` en los iconos `<i>` previene lecturas redundantes, mientras que las clases `focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-luxury-gold` proporcionan una experiencia estandarizada y accesible con el teclado.
**Action:** Aplicar sistemáticamente `aria-label` a botones/enlaces de solo icono, esconder iconos puramente decorativos de los lectores de pantalla usando `aria-hidden="true"`, y siempre incluir los estilos estandarizados `focus-visible` en elementos interactivos.
