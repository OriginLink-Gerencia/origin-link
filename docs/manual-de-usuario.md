# Manual de usuario de Origin Link

Origin Link es una aplicación web para planificar el abastecimiento de café verde. Conecta a las **tostadoras** con sus **proveedores** (cooperativas y fincas), y ayuda a decidir **cuánto y cuándo comprar** a partir del consumo real de cada tostadora.

Este manual explica qué puede hacer cada tipo de cuenta, paso a paso. Para comprobar que todo funciona con datos de ejemplo, consulta la [Guía de pruebas](guia-de-pruebas.md).

## Contenido

1. [Conceptos básicos](#1-conceptos-básicos)
2. [Entrar al sistema](#2-entrar-al-sistema)
3. [Manual de la tostadora](#3-manual-de-la-tostadora)
4. [Manual de la cooperativa o proveedor](#4-manual-de-la-cooperativa-o-proveedor)
5. [Cómo funciona el pronóstico](#5-cómo-funciona-el-pronóstico)
6. [Preguntas frecuentes](#6-preguntas-frecuentes)
7. [Glosario](#7-glosario)

---

## 1. Conceptos básicos

| Concepto | Qué significa |
|---|---|
| **Tostadora** | Empresa que compra café verde y lo tuesta. Es quien planifica sus compras |
| **Proveedor (cooperativa)** | Organización que vende café verde y publica sus lotes |
| **Directorio** | Lista privada de proveedores de la tostadora. Puede incluir proveedores que no usan Origin Link |
| **Vínculo** | Relación aprobada entre una tostadora y una cooperativa. Solo con vínculo la tostadora ve los lotes publicados y puede comprarlos |
| **Lote** | Una partida de café verde con su ficha de origen, calidad y condiciones de venta |
| **Compra** | Acuerdo de compra de una cantidad de un lote a un precio y con una entrega acordada |
| **Recepción** | Registro de lo que realmente llegó: peso, precio final y calidad |
| **Inventario** | Existencias de café verde por lote, con sus movimientos |

**Cada cuenta tiene un solo rol.** Una cuenta de tostadora no puede publicar lotes, y una de cooperativa no ve inventario ni pronóstico. Si abres una pantalla que no te corresponde, verás "Acceso restringido".

**Seguridad y privacidad.** Cada organización solo ve sus propios datos. Los proveedores solo ven las compras que hacen las tostadoras vinculadas sobre sus lotes. Los lotes que la tostadora registra a mano y sus documentos propios son privados.

---

## 2. Entrar al sistema

### Crear una cuenta de tostadora
1. En la pantalla de entrada pulsa **Registrar una tostadora**.
2. Escribe el nombre de la organización, tu nombre, tu correo y una contraseña de **8 caracteres o más**.
3. Pulsa **Crear cuenta**. Entras directamente al sistema.

### Crear una cuenta de cooperativa
Las cooperativas **no se registran por su cuenta**: se registran desde la **invitación** de una tostadora (ver [4.1](#41-aceptar-una-invitación)).

### Iniciar y cerrar sesión
- Escribe tu correo y contraseña y pulsa **Iniciar sesión**.
- Para salir, pulsa **Cerrar sesión** al pie del menú lateral.

### Otras opciones de la barra superior
- **Idioma:** cambia entre español e inglés.
- **Tema:** alterna entre claro y oscuro (se recuerda en ese navegador).

---

## 3. Manual de la tostadora

Menú lateral: **Resumen, Inventario, Pronóstico, Lotes, Compras, Proveedores**.

### 3.1 Registrar a tus proveedores
*Proveedores → Registrar proveedor.*

1. Escribe el **nombre** (obligatorio), la región de origen, la persona de contacto, el correo y el teléfono.
2. Pulsa **Guardar proveedor**. Aparece en tu *Directorio privado*.
3. Para corregir datos usa **Editar contacto** en su tarjeta. Si el proveedor ya está vinculado o invitado, el correo no se puede cambiar.

Cada tarjeta muestra, cuando ya hay entregas, los kilos recibidos, las entregas a tiempo y las compras recibidas. El botón **Historial de compras** lleva a las compras de ese proveedor.

### 3.2 Invitar a un proveedor a vincularse
Para ver los lotes publicados de una cooperativa y comprarlos, la cooperativa debe vincularse contigo:

1. En la tarjeta del proveedor pulsa **Invitar proveedor**.
2. Aparece un enlace con su fecha de vencimiento. Pulsa **Copiar enlace** y envíalo por correo o mensaje.
3. La cooperativa abre el enlace, crea su cuenta (o entra con la suya) y acepta.
4. Tu proveedor aparece como **Pendiente de aprobación**: la cooperativa debe verificar quién eres y aprobarte. Hasta entonces no ves sus lotes ni puedes comprar.
5. Cuando la cooperativa te aprueba, el proveedor pasa a **Vinculado**.

Si la cooperativa te rechaza, vuelve a quedar sin vincular y puedes invitarla otra vez.

### 3.3 Registrar un lote manual
Si tu proveedor no usa Origin Link, puedes registrar sus lotes tú mismo para que entren a tu inventario y pronóstico.

1. *Lotes → Registrar lote manual* (aparece si tienes proveedores sin vincular).
2. Elige el proveedor y completa la ficha (ver [4.2](#42-publicar-un-lote) para los campos).
3. Pulsa **Guardar lote privado**. Solo tu organización lo ve.

### 3.4 Consultar lotes y comparar
*Lotes.* Verás los lotes de tus proveedores vinculados y tus lotes manuales.

- **Buscar** por código del lote, código del proveedor, finca, zona, región o nombre del proveedor.
- **Filtrar** por proveedor, proceso o solo los disponibles.
- **Comparar:** marca *Comparar* en dos a cuatro lotes y pulsa **Comparar lotes** para verlos lado a lado.
- Pulsa un lote para abrir su **ficha** con origen, calidad, condiciones y documentos.

### 3.5 Documentos del lote
En la ficha del lote, sección de documentos:

- Puedes **descargar** las fichas técnicas y análisis que adjuntó el proveedor.
- Puedes **adjuntar los tuyos** (guías de transporte, análisis propios, respaldos): elige el tipo, el archivo y pulsa **Adjuntar documento**. Son **privados** de tu tostadora.
- Formatos permitidos: PDF, imagen, Word, Excel o CSV. Máximo **5 MB** por archivo y **10 documentos** por lote.
- Solo puedes eliminar lo que tú adjuntaste.

### 3.6 Registrar una compra
En la ficha de un lote vinculado, sección **Registrar compra acordada**:

| Campo | Qué poner |
|---|---|
| Cantidad acordada (kg) | No menos del pedido mínimo del lote. Si el lote se vende en sacos, usa múltiplos del saco |
| Precio acordado | Precio por kg pactado |
| Entrega acordada | Fecha en que el proveedor entregará |
| Moneda de la operación | Soles (PEN) o Dólares (USD) |
| Tipo de cambio | Obligatorio solo en dólares: soles por cada dólar |
| Aplicar IGV / IGV (%) | Marca la casilla si la compra lleva IGV; el porcentaje sugerido es 18 |

Pulsa **Confirmar compra**. En *Compras* verás el importe, el IGV, el total con IGV y, si es en dólares, el total convertido a soles.

> La compra **no descuenta** la disponibilidad del lote: esa cifra la actualiza la cooperativa.

### 3.7 Recibir una compra
*Compras → Registrar recepción de compra #N.*

1. **Peso recibido (kg):** lo que realmente llegó. Si difiere de lo acordado, escribe el motivo en **Observaciones de entrega**.
2. **Precio final:** por defecto es el acordado. Si cambió, escribe el **Motivo de la variación de precio**. La compra conserva el precio acordado y la recepción guarda el final.
3. **Evaluación de calidad al recibir (opcional):** puntaje de cata (0 a 100), humedad (%), actividad de agua (0 a 1), notas de sabor y de aroma, y resultados de control o laboratorio.
4. Pulsa **Confirmar recepción**.

La compra pasa a **Recibida** y las existencias del lote aumentan en lo recibido. Una compra recibida no se puede recibir de nuevo. Los documentos de la recepción (guías, análisis) se adjuntan en la ficha del lote.

Con *Mostrar compras* puedes ver todas, solo las pendientes o solo las recibidas.

### 3.8 Inventario y movimientos
*Inventario.*

- **Existencias por lote:** cuánto café verde tienes de cada lote.
- **Registrar movimiento:** elige el lote y el tipo.

| Tipo | Úsalo para | Cantidad | Motivo |
|---|---|---|---|
| Consumo | El café que sacaste a tostar | Positiva | Opcional |
| Merma | Pérdidas (piedras, defectos, humedad) | Positiva | Opcional |
| Ajuste | Corregir el conteo físico | Con signo (+ o −) | **Obligatorio** |

No puedes sacar más de lo que hay: el sistema rechaza el movimiento. Los lotes consumidos por completo dejan de aparecer en las existencias.

- **Historial de movimientos:** del más reciente al más antiguo; filtra por lote. Cada entrada por recepción enlaza a su compra, para seguir el rastro del café.

### 3.9 Cargar tu historial de consumo
El pronóstico necesita saber cuánto café verde consumes cada semana. Tienes dos formas de dárselo, y puedes combinarlas.

**A) Importar un archivo.** *Inventario → Importar historial de consumo.*

1. Prepara un archivo **.csv o .xlsx** con dos columnas, con estos nombres exactos: `fecha` y `kg_consumidos`.
2. Usa fechas `AAAA-MM-DD` (también acepta `DD/MM/AAAA`). Puede haber varias filas por semana: se suman.

```
fecha,kg_consumidos
2026-10-05,14.5
2026-10-12,13.8
```

3. Elige el archivo. Si hay errores, el sistema te dice qué fila falló (fecha inválida, número negativo, vacío) y **no guarda nada** hasta que lo corrijas. Si vuelves a importar semanas ya cargadas, se **corrigen** y no se duplican.

**B) Registrar consumos día a día.** Cada movimiento de tipo *Consumo* cuenta para el historial. Si no tienes Excel, empieza así: con las semanas que acumules el pronóstico se va activando (ver [sección 5](#5-cómo-funciona-el-pronóstico)).

Límites del archivo: hasta 20 000 filas y 2 MB.

### 3.10 Pronóstico y reposición
*Pronóstico.* Aquí ves cuánto café verde necesitarás en las próximas cuatro semanas.

- **Necesidad neta de reposición:** lo que falta comprar descontando tus existencias y las compras que ya vienen en camino.
- **Consumo semanal** y **Cobertura en almacén** (cuántos días te alcanza lo que tienes).
- **Demanda prevista:** gráfico y tabla de las próximas cuatro semanas (alterna con *Gráfico* y *Tabla*).
- **Método y evaluación:** qué método se usó y su error de referencia (MAPE) sobre tus últimas semanas.
- **Simular el plazo de reposición:** elige un lote y verás hasta cuándo puedes esperar para comprar, según el plazo de entrega y el pedido mínimo del proveedor.
- **Propuesta de compra por sacos:** si el lote declara el peso del saco, la cantidad propuesta se redondea hacia arriba al saco completo.
- **Presupuesto estimado de la reposición:** cuánto costaría reponer, con el precio medio de tus compras de los últimos 90 días, desglosado por tipo de grano. Las compras en dólares se convierten con su tipo de cambio. Si no tienes compras recientes, no hay estimado.
- **Del pedido tostado al café verde:** escribe cuántos kilos de café **tostado** necesitas y el **rendimiento del tostado** (por defecto 80 %, entre 50 % y 100 %); te dice cuántos kilos de café **verde** debes comprar (tostado ÷ rendimiento, redondeado hacia arriba). **Guardar rendimiento como predeterminado** lo recuerda; **Cálculos guardados** muestra tu historial.

### 3.11 Resumen y alertas
*Resumen* es tu panel de inicio: el plan de reposición, el balance a cuatro semanas (consumo previsto, inventario, por recibir y pendiente de cubrir) y el panel **Requiere atención**:

- **Alerta de stock bajo:** tus existencias duran menos que el plazo de entrega. Hay que comprar ya.
- **Próxima reposición:** se acerca la fecha límite para comprar.
- **Compras por recibir:** cada compra pendiente con su fecha de entrega.

---

## 4. Manual de la cooperativa o proveedor

Menú lateral: **Vínculos y pedidos, Mis lotes, Publicar lote**.

### 4.1 Aceptar una invitación
Una tostadora te envía un enlace de invitación.

1. Abre el enlace. Verás quién te invita.
2. **Si no tienes cuenta:** pulsa *Crear cuenta de cooperativa*, confirma el nombre de tu organización, escribe tu nombre, correo y contraseña (8 o más caracteres) y pulsa **Crear cuenta y aceptar**.
3. **Si ya tienes cuenta:** inicia sesión y acepta con *Entrar y aceptar*, o con *Aceptar invitación con mi cuenta actual* si ya estás dentro.
4. Si el enlace dice "Invitación no válida o vencida", pídele a la tostadora uno nuevo. Cada enlace sirve una sola vez y vence.

### 4.2 Aprobar o rechazar a un comprador
Aceptar la invitación **no** da acceso inmediato. En *Vínculos y pedidos*, el panel **Solicitudes de compradores por aprobar** muestra los datos de cada tostadora (RUC, contacto, correo).

- **Aprobar comprador:** la tostadora pasa a *Tostadoras vinculadas*; desde ese momento ve tus lotes y puede comprarlos.
- **Rechazar:** la solicitud se descarta y la tostadora no accede a tus lotes. Podría invitarte otra vez.

**Hasta que apruebes a un comprador no puedes publicar lotes**: la publicación exige al menos un vínculo aprobado.

### 4.3 Publicar un lote
*Publicar lote.* El formulario tiene cuatro bloques.

**Origen**

| Campo | Ejemplo |
|---|---|
| Región de origen | Cajamarca |
| Zona o localidad | Jaén |
| Parcela o finca | Finca El Mirador |
| Altitud (m s. n. m.) | 1650 |
| Variedad | Caturra (hay sugerencias; puedes escribir otra, como Gesha) |
| Proceso | Lavado, Natural, Honey, Anaeróbico, Fermentación prolongada u Otro |
| Detalle del proceso | Obligatorio con «Otro»; útil para métodos combinados |
| Año de cosecha | 2026 |

**Identificación y escala**

| Campo | Ejemplo |
|---|---|
| Código del lote | VV-2026-01 |
| Código del proveedor | PE-VV (dos letras de país, guion y 2 a 8 siglas; se guarda en mayúsculas) |
| Escala del lote | Nanolote, Lote grande o Lote masivo (la eliges tú; no se calcula sola) |

**Calidad declarada** (todo opcional)

| Campo | Rango |
|---|---|
| Puntaje de cata | 0 a 100 |
| Humedad (%) | 0 a 100 |
| Actividad de agua (a_w) | 0 a 1 |
| Densidad y su unidad | g/L o kg/m³ (la unidad es obligatoria si indicas densidad) |

**Condiciones de venta**

| Campo | Ejemplo |
|---|---|
| Moneda del precio | Soles o Dólares |
| Presentación: kg por saco | 46 o 69 (permite que las tostadoras compren y planifiquen por sacos) |
| Precio por kg | 28.50 |
| Disponibilidad (kg) | 300 |
| Pedido mínimo (kg) | 30 |
| Plazo de entrega (días) | 10 |
| Ficha de muestra o evaluación | Texto libre |

Pulsa **Publicar para tostadoras vinculadas**. El lote lo ven solo tus tostadoras vinculadas.

### 4.4 Mantener tus lotes al día
*Mis lotes* lista tus lotes, con buscador y filtros.

- Abre un lote y pulsa **Editar lote y disponibilidad** para cambiar datos, precio o disponibilidad. **Actualiza la disponibilidad** cuando entregues: las compras de las tostadoras no la descuentan por sí solas.
- Si la disponibilidad queda por debajo del pedido mínimo, el lote aparece como no disponible para comprar.

### 4.5 Documentos
En la ficha del lote puedes adjuntar fichas técnicas, análisis de calidad, certificaciones y respaldos de trazabilidad. Los ven las tostadoras que ven ese lote. PDF, imagen, Word, Excel o CSV; máximo 5 MB por archivo y 10 por lote. Solo tú puedes eliminar los que adjuntaste. No ves los documentos privados de las tostadoras.

### 4.6 Seguir los pedidos
En *Vínculos y pedidos*, **Pedidos de mis tostadoras** muestra las compras de tus tostadoras vinculadas sobre tus lotes: cantidad, fecha, entrega acordada, lo recibido y el estado.

---

## 5. Cómo funciona el pronóstico

El pronóstico estima cuánto café verde consumirá tu tostadora en las próximas **cuatro semanas**.

1. **Tu historial.** Se arma con el consumo que importaste y el que registraste como movimientos de *Consumo*, sumado por semana (de lunes a domingo). Las semanas sin datos cuentan como cero. **La semana en curso no se usa**, porque está incompleta y bajaría el promedio.
2. **Qué método se usa según tu historial:**

| Semanas de historial | Método | Qué ves |
|---|---|---|
| Menos de 4 | No se puede pronosticar | Un aviso de que faltan semanas |
| De 4 a 33 | **Promedio móvil** de 4 semanas | Un pronóstico estable, con el motivo explicado en *Método y evaluación* |
| 34 o más | **Red neuronal TCN** (si el modelo está disponible) | Un pronóstico que puede seguir tendencias y estacionalidad |

3. **La TCN** es un modelo de aprendizaje automático ya entrenado con datos de varias tostadoras; no se entrena con tus archivos. Solo usa tu historial para predecir. Si el modelo no está disponible o falla, el sistema usa el promedio móvil y te lo dice.
4. **Qué hace el sistema con el pronóstico.** Resta lo que ya tienes y lo que viene en camino, mira el plazo de entrega del proveedor y su pedido mínimo, y te dice **cuánto** y **hasta cuándo** conviene comprar.
5. **Evaluación.** *Método y evaluación* muestra el error de referencia (MAPE): qué tan lejos habría estado el método en tus propias últimas semanas.

---

## 6. Preguntas frecuentes

**No tengo un Excel con mi consumo. ¿Puedo usar la aplicación?**
Sí. Registra cada consumo como movimiento desde el primer día. Con 4 semanas completas ya hay pronóstico (promedio móvil) y con 34 semanas pasa a la TCN. Mientras tanto puedes usar las compras, la recepción, el inventario y las alertas.

**¿Por qué mi pronóstico dice "Sin historial"?**
Porque aún no hay semanas completas de consumo. La semana en curso no cuenta. Importa un archivo o registra consumos y vuelve la semana siguiente.

**¿Qué pasa si me equivoco en la importación?**
Si el archivo tiene errores no se guarda nada y se indican las filas. Si ya lo cargaste, importa de nuevo el archivo corregido: las semanas se reemplazan, no se duplican.

**Mi proveedor figura "Pendiente de aprobación". ¿Qué hago?**
Pídele a la cooperativa que entre a *Vínculos y pedidos* y pulse **Aprobar comprador**. Hasta entonces no verás sus lotes.

**La cooperativa no puede publicar un lote.**
Debe tener al menos una tostadora aprobada. Apruébala primero en *Vínculos y pedidos*.

**¿Por qué no puedo comprar un lote?**
Casi siempre es porque la disponibilidad es menor que el pedido mínimo, o porque el vínculo aún no fue aprobado.

**Compré, pero la disponibilidad del lote no bajó.**
Es lo esperado: la actualiza la cooperativa al entregar.

**El peso que llegó fue distinto al acordado.**
Registra el peso real y escribe el motivo en *Observaciones de entrega*. La diferencia queda en la compra.

**El precio final no coincide con el acordado.**
Cámbialo en la recepción y escribe el motivo. La compra conserva el precio acordado para poder comparar.

**¿Cómo registro una compra en dólares?**
Elige *Dólares (USD)* como moneda de la operación y escribe el tipo de cambio (soles por dólar). El sistema guarda ese tipo de cambio en la compra y calcula el total en soles.

**¿Se calcula el IGV solo?**
Solo si marcas **Aplicar IGV a esta compra**. El porcentaje se propone en 18 y puedes cambiarlo. Consulta con tu contador qué corresponde en cada operación.

**Intenté sacar más café del que hay y no me deja.**
El sistema no permite existencias negativas. Revisa el lote y, si el conteo físico es distinto, registra un *Ajuste* con motivo.

**El enlace de invitación dejó de funcionar.**
Vence con el tiempo y solo se usa una vez. Pide una invitación nueva.

**Olvidé mi contraseña.**
Por ahora el sistema no tiene recuperación automática: contacta al equipo de Origin Link.

---

## 7. Glosario

| Término | Significado |
|---|---|
| **a_w (actividad de agua)** | Medida de qué tan "libre" está el agua en el grano (0 a 1); influye en su conservación |
| **Ajuste** | Movimiento de inventario para corregir el conteo físico; puede ser positivo o negativo |
| **Cobertura** | Cuántos días o semanas te alcanzan las existencias al ritmo de consumo previsto |
| **Escala del lote** | Clasificación por tamaño: nanolote, lote grande o lote masivo |
| **IGV** | Impuesto General a las Ventas |
| **MAPE** | Error porcentual medio; mientras menor, más cerca estuvo el pronóstico de la realidad |
| **Merma** | Pérdida de café verde (piedras, defectos, humedad) |
| **Pedido mínimo** | Cantidad mínima que el proveedor acepta vender |
| **Plazo de entrega** | Días entre la compra y la llegada del café |
| **Promedio móvil** | Pronóstico basado en el promedio de las últimas 4 semanas |
| **Rendimiento del tostado** | Fracción del peso que se conserva al tostar (0,80 significa que 1 kg verde da 0,8 kg tostado) |
| **TCN** | Red neuronal convolucional temporal usada para pronosticar con 34 o más semanas |
| **Trazabilidad** | Poder seguir el café desde su origen y lote hasta la recepción y el consumo |
