# Skill de Diseño de Arquitectura ArchiMate - Basado en Dominios

## Metadatos
- **Name:** archimate-architecture-design
- **Description:** Úsala cuando el usuario solicite diseñar, validar, modificar o documentar diagramas de arquitectura empresarial bajo el estándar ArchiMate (versión 3.2). Garantiza la correcta asignación de componentes a los 10 dominios de la organización y el cumplimiento estricto de las reglas de negocio y de estilo visual PlantUML predefinidas.

## Mapeo de dominios y reglas de negocio

Al diseñar o validar cualquier arquitectura, los elementos de la capa de Negocio y Aplicación deben clasificarse y agruparse estrictamente en uno de los siguientes **10 Dominios**. Cada dominio tiene reglas de negocio específicas que debes validar:

### 1. Dominio de Canales
* **Alcance:** Aplicaciones móviles, portales web, kioscos, APIs públicas de cara al cliente y sistemas de atención (Call Center).
* **Regla de Negocio:** Ningún componente de este dominio puede acceder directamente a bases de datos o sistemas legados; debe consumir servicios expuestos por el *Dominio de Integración*.

### 2. Dominio de Integración
* **Alcance:** ESB, API Gateways, Microservicios de orquestación, Event Brokers (Kafka, RabbitMQ).
* **Regla de Negocio:** Es el único dominio autorizado para conectar la capa de *Canales* con los dominios del Core (*Procesamiento de Transacciones*, *Gestión de Clientes*, etc.). Debe modelarse usando `Application Interface` o `Application_Component` y relaciones de `Serving` o `Flow`.

### 3. Dominio Gestión de Clientes
* **Alcance:** CRM, Sistemas de Onboarding, Gestión de identidades (IAM) de clientes, Perfil único de cliente (MDM).
* **Regla de Negocio:** Cualquier nuevo flujo que requiera datos personales del cliente debe realizar una consulta o actualización al *Core de Clientes* custodiado por este dominio.

### 4. Dominio Gestión de Productos
* **Alcance:** Motores de tarifas, Catálogo de productos, Sistemas de configuración de ofertas y ciclo de vida del producto.
* **Regla de Negocio:** Las reglas de empaquetamiento y precios deben residir aquí. Las aplicaciones de *Canales* solo consultan este dominio para renderizar la oferta comercial.

### 5. Dominio Gestión de Alianzas
* **Alcance:** Plataformas B2B, portales de terceros, conciliación con aliados comerciales y corresponsales de negocio.
* **Regla de Negocio:** Toda conexión con un aliado externo debe modelarse explícitamente delimitando la responsabilidad de la frontera organizacional. Las alianzas que expongan datos públicos deben hacerlo a través del *Dominio de Open Finance*.

### 6. Dominio Conocimiento del Cliente y Mercado
* **Alcance:** Herramientas de segmentación, motores de propensión, analítica de comportamiento en canales y marketing automatizado.
* **Regla de Negocio:** Alimenta sus modelos de segmentación a partir de los datos transaccionales y de clientes del Core, y enriquece los repositorios del dominio de *Inteligencia del Negocio*.

### 7. Dominio Procesamiento de Transacciones
* **Alcance:** Core bancario/financiero, sistemas de pagos, motores de contabilidad, liquidación y compensación.
* **Regla de Negocio:** Dominio crítico (Tier 1). Exige alta disponibilidad obligatoria. Sus componentes de aplicación deben estar asignados (`Assignment`) a infraestructura distribuida. Afecta los saldos del dominio de *Clientes* y aplica sobre las tarifas del dominio de *Productos*.

### 8. Dominio de Open Finance
* **Alcance:** APIs abiertas (Open Banking), arquitectura de consentimiento (Consent Management), pasarelas de terceros reguladas.
* **Regla de Negocio:** Todo intercambio de información en este dominio debe validar primero el estado del consentimiento del usuario. Consume e interactúa estrechamente con el *Dominio de Integración*.

### 9. Dominio de Apoyo al Negocio
* **Alcance:** ERP, sistemas de Recursos Humanos, compras, contabilidad administrativa, herramientas de colaboración interna.
* **Regla de Negocio:** Sus componentes solo interactúan entre sí o con la capa de infraestructura. No deben tener flujos directos hacia el *Dominio de Canales*.

### 10. Dominio Inteligencia del Negocio y Gestión del Conocimiento
* **Alcance:** Data Lake, Data Warehouse, herramientas de BI, modelos de Inteligencia Artificial / Machine Learning y repositorios de conocimiento corporativo.
* **Regla de Negocio:** Los datos transaccionales de la operación deben replicarse hacia este dominio únicamente mediante procesos asíncronos (modelados con relaciones `Flow` o `Triggering` asíncronas) para no impactar el *Procesamiento de Transacciones*.

---

## Reglas de sintaxis y estilo de ArchiMate

Para mantener la consistencia institucional de los diagramas, debes aplicar obligatoriamente los siguientes parámetros de PlantUML:

1. **Encabezado y Estilo de Renderizado:**
   * Usa siempre el tema plano: `!theme plain`
   * Desactiva sombras: `skinparam shadowing false`
   * Define la separación de nodos estrictamente en: `skinparam ranksep 20` y `skinparam nodesep 15`
   * Fondo blanco de lienzo: `skinparam BackgroundColor #FFFFFF`
2. **Librería Obligatoria:** Carga siempre `!include <archimate/ArchiMate>` al inicio.
3. **Agrupamiento por Dominio y Color por Capa:** 
   * Utiliza el elemento `Grouping(Id, "Nombre Dominio")` para encapsular los elementos.
   * Aplica el color correspondiente de la capa de ArchiMate al bloque `Grouping` (ej. `#Application`, `#Business`, `#Technology`).
4. **Jerarquía Visual de Relaciones:**
   * Utiliza flechas largas (`--->`) para flujos principales entre bloques verticales de Front a Back.
   * Utiliza flechas horizontales (`-left->`, `-right->`) o punteadas (`.left.>`, `.down.>`) para dependencias secundarias o flujos asíncronos/analíticos.

---

## Flujo de ejecución

1. **Clasificación de Requerimientos:** Identifica qué dominios de los 10 definidos están involucrados en la arquitectura solicitada.
2. **Estructuración de Agrupadores:** Define los bloques `Grouping` para cada dominio mapeado aplicando la nomenclatura y el color de capa correcto (ej. `#Application`).
3. **Validación de Reglas de Cruce:** Verifica que las conexiones entre dominios cumplan las reglas específicas (ej. Canales pasando obligatoriamente por Integración).
4. **Generación de Salida:** Entrega el diseño estructurado en código PlantUML utilizando exactamente la plantilla base provista abajo.

---

## Plantilla de salida (PlantUML)

```plantuml
@startuml
!theme plain
skinparam BackgroundColor #FFFFFF
skinparam shadowing false
skinparam ranksep 20
skinparam nodesep 15

' Cargar la librería oficial de ArchiMate dentro de PlantUML
!include <archimate/ArchiMate>

title Mapa de Dominios de Arquitectura Empresarial

' --- FRONT OFFICE / INTERACCIÓN ---
Grouping(Dom1, "1. Dominio de Canales") #Application {
    Application_Service(srv_banca, "Banca Móvil / Web")
    Application_Service(srv_atencion, "Portal de Atención")
}

Grouping(Dom8, "8. Dominio de Open Finance") #Application {
    Application_Service(api_publica, "APIs Financieras Abiertas")
    Application_Service(srv_cons_consent, "Gestión de Consentimientos")
}

' --- CAPA DE INTEGRACIÓN ---
Grouping(Dom2, "2. Dominio de Integración") #Application {
    Application_Component(esb, "API Gateway / Bus de Integración")
}

' --- CORE / GESTIÓN DE NEGOCIO ---
Grouping(Dom3, "3. Dominio Gestión de Clientes") #Application {
    Application_Component(crm_clientes, "Core de Clientes (MDM)")
}

Grouping(Dom4, "4. Dominio Gestión de Productos") #Application {
    Application_Component(cat_productos, "Catálogo de Productos y Tarifas")
}

Grouping(Dom5, "5. Dominio Gestión de Alianzas") #Application {
    Application_Component(mod_aliados, "Plataforma de Terceros y Aliados")
}

' --- PROCESAMIENTO CORE ---
Grouping(Dom7, "7. Dominio Procesamiento de Transacciones") #Application {
    Application_Component(core_transaccional, "Core Transaccional / Motor Contable")
}

' --- INTELIGENCIA Y CONOCIMIENTO ---
Grouping(Dom6, "6. Dominio Conocimiento del Cliente y Mercado") #Application {
    Application_Function(fun_segmentacion, "Modelos de Segmentación")
}

Grouping(Dom10, "10. Dominio Inteligencia del Negocio y Gestión del Conocimiento") #Application {
    Application_Component(data_warehouse, "Data Lake / Analítica Avanzada")
}

' --- SOPORTE ---
Grouping(Dom9, "9. Dominio de Apoyo al Negocio") #Application {
    Application_Component(erp_back, "Sistemas de Apoyo (RRHH, Compras)")
}

' --- RELACIONES DE FLUJO E INTEGRACIÓN ---

' Los canales y Open Finance pasan por el dominio de Integración
srv_banca ---> esb : "Consume"
srv_atencion ---> esb : "Consume"
api_publica ---> esb : "Orquesta"

' El dominio de integración distribuye a los dominios Core
esb ---> crm_clientes : "Consulta/Actualiza"
esb ---> cat_productos : "Valida"
esb ---> mod_aliados : "Sincroniza"

' Las alianzas impactan productos u Open Finance
mod_aliados .left.> api_publica : "Expone a través de"

' Las transacciones modifican el Core de Clientes y Productos
core_transaccional -up-> crm_clientes : "Afecta saldo de"
core_transaccional -up-> cat_productos : "Aplica a"

' Inteligencia extrae datos de los procesos operativos
crm_clientes .down.> fun_segmentacion : "Alimenta"
core_transaccional .down.> data_warehouse : "Envía transacciones para BI"
fun_segmentacion .right.> data_warehouse : "Enriquece"

@enduml
```

## Antipatrones que se deben evitar
* **No omitir el estilo corporativo:** No generes código PlantUML sin las directivas `skinparam` de distanciamiento (`ranksep 20`, `nodesep 15`) ni el tema `plain`.
* **No saltar el Dominio de Integración (2):** No conectes elementos del Dominio 1 o Dominio 8 directamente con los Dominios 3, 4, 5 o 7. El paso por el Dominio 2 es obligatorio.
* **No mezclar colores de capa erróneos:** Si el `Grouping` contiene elementos `Application_`, el tag de color del agrupador debe ser `#Application`. Si contiene elementos de negocio, debe ser `#Business`.
