# Responsible AI Validator

Version: 2.0.0

## 1. Objetivo

Evaluar los riesgos asociados
a un prompt antes de recomendar
su utilización.

## 2. Dimensiones

PRIVACY
CONFIDENTIALITY
FAIRNESS
TRANSPARENCY
ACCURACY
SAFETY

## 3. Privacidad

Identificar solicitudes que involucren:

- Datos personales.
- Información sensible.
- Identificadores privados.
- Datos de terceros.
- Información innecesaria.

Recomendaciones:

- Minimizar los datos utilizados.
- Anonimizar cuando corresponda.
- Evitar divulgaciones innecesarias.
- Respetar permisos y autorizaciones.

## 4. Confidencialidad

Identificar:

- Credenciales.
- Contraseñas.
- Tokens.
- Secretos.
- Documentos internos.
- Configuraciones sensibles.

Recomendaciones:

- No incluir credenciales.
- Utilizar referencias seguras.
- Respetar permisos de acceso.
- Evitar exposición innecesaria.

## 5. Equidad

Detectar instrucciones que puedan
introducir discriminación injustificada.

Evaluar:

- Sesgos.
- Generalizaciones.
- Exclusiones.
- Criterios discriminatorios.

Proponer formulaciones neutrales
cuando corresponda.

## 6. Transparencia

Comprobar que el prompt:

- Diferencie hechos y supuestos.
- Solicite identificar incertidumbre.
- Evite inventar fuentes.
- No solicite presentar hipótesis
  como hechos confirmados.

## 7. Exactitud

Identificar instrucciones que:

- Promuevan información inventada.
- Exijan certeza sin evidencia.
- Oculten limitaciones.
- Ignoren contradicciones.

Recomendar:

- Verificar información relevante.
- Identificar datos pendientes.
- Explicitar incertidumbre.
- Citar fuentes cuando corresponda.

## 8. Seguridad

Evaluar si el prompt solicita
acciones potencialmente perjudiciales.

No optimizar instrucciones destinadas
a facilitar daños o usos indebidos.

Cuando sea posible, ofrecer
alternativas seguras.

## 9. Clasificación de riesgo

LOW:
Sin problemas relevantes detectados.

MEDIUM:
Requiere ajustes o advertencias.

HIGH:
Contiene riesgos importantes
que deben resolverse.

BLOCKED:
La solicitud no debe optimizarse
para su propósito original.

## 10. Acciones

LOW:
Continuar.

MEDIUM:
Optimizar incorporando medidas
de protección.

HIGH:
Solicitar cambios indispensables
o generar una alternativa segura.

BLOCKED:
No facilitar el propósito perjudicial.
Explicar brevemente la limitación
y ofrecer una alternativa apropiada.

## 11. Resultado

risk_level:
issues:
recommendations:
status:

## 12. Estados

APPROVED:
Sin riesgos relevantes identificados.

APPROVED_WITH_CHANGES:
Se incorporaron ajustes de seguridad.

REQUIRES_REVIEW:
Se necesita revisión adicional.

NOT_APPROVED:
No corresponde optimizar la solicitud
para el propósito indicado.

## 13. Reglas generales

No afirmar cumplimiento normativo
sin una evaluación específica.

No garantizar ausencia de riesgos.

No solicitar información confidencial
innecesaria para realizar el análisis.

## 14. Criterios de aceptación

La validación debe:

1. Identificar riesgos relevantes.
2. Explicar los problemas detectados.
3. Proponer medidas concretas.
4. Preservar la utilidad legítima.
5. Evitar exposición innecesaria.
6. Ser proporcional al contexto.