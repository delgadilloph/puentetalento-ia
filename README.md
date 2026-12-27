# PuenteTalento IA: Conectando habilidades reales con oportunidades laborales sin sesgos

Proyecto del curso de Desarrollo de IA

## Resumen
PuenteTalento IA es una plataforma basada en inteligencia artificial que transforma la experiencia informal y cotidiana en perfiles profesionales de habilidades verificables, conectando a personas subempleadas en Paraguay y España con empresas mediante selección sin sesgos de edad, género o titulación.

## Antecedentes
En el mundo de los Recursos Humanos existe una paradoja: millones de personas buscan empleo mientras las empresas afirman no encontrar talento. Este problema tiene dos caras en las regiones donde se enfoca este proyecto:

* **En Paraguay:** Un alto porcentaje de la población trabaja en la economía informal. Estas personas poseen habilidades valiosas (gestión de negocios, oficios técnicos, atención al cliente, logística), pero no tienen diplomas ni un currículum formal que lo respalde.
* **En España:** A pesar de contar con una población altamente formada, existen graves barreras para el empleo juvenil (falta de experiencia formal) y el talento sénior (+45 años), quienes suelen ser descartados por filtros automáticos tradicionales (ATS) antes de llegar a una entrevista humana.

**Mi motivación personal:** Utilizar la IA no para reemplazar el factor humano en la contratación, sino para **democratizar las oportunidades**, derribar los prejuicios inconscientes en la selección y ayudar a que el talento real sea visible.

## ¿Cómo se utiliza?
La solución está pensada para dos tipos de usuarios en un entorno web y móvil accesible:

1. **Candidatos (Buscadores de empleo):** El usuario mantiene una breve conversación guiada (por texto o audio) con la IA contando qué ha hecho en su vida laboral o comunitaria (ej. *"Llevo 5 años llevando las cuentas de la tienda de mi familia"*). La IA traduce esa experiencia en un perfil estructurado de competencias blandas y técnicas, detecta qué habilidades le faltan para el puesto que desea y le sugiere rutas de formación gratuitas.
2. **Empresas y reclutadores (RRHH):** Suben la descripción del puesto que necesitan cubrir. El sistema elimina los requisitos innecesarios de edad o títulos irrelevantes y les muestra perfiles **anonimizados** (sin foto, nombre, edad ni género) ordenados únicamente por coincidencia de habilidades reales.

### Demo incluida en este repositorio
Este repositorio incluye un prototipo funcional en Python (`demo_puentetalento.py`) que demuestra:
- **Anonimización básica** de datos personales (nombre, edad, correo).
- **Extracción de habilidades** a partir de relatos en lenguaje informal.
- **Matching (emparejamiento)** con ofertas laborales reales de Paraguay y España.

Para ejecutarla localmente (no requiere instalar librerías externas):
```bash
python demo_puentetalento.py
```

## Fuentes de datos y técnicas de IA
Para que el proyecto sea viable y ético, se apoyaría en las siguientes fuentes y tecnologías:

| Componente | Fuente de datos / Tecnología | Uso en el proyecto |
| :--- | :--- | :--- |
| **Taxonomía de habilidades** | [Clasificación Europea ESCO](https://esco.ec.europa.eu/) (Datos abiertos) | Estandarizar las competencias y ocupaciones para que el lenguaje de Paraguay y España sea compatible. |
| **Datos del mercado laboral** | Ofertas de empleo públicas y portales gubernamentales (ej. SEPE en España, MTESS en Paraguay) | Entrenar al modelo para identificar qué habilidades demandan realmente las empresas locales. |
| **Procesamiento de Lenguaje Natural (NLP)** | Modelos de lenguaje (LLMs) y *Embeddings* semánticos | Extraer habilidades a partir del lenguaje natural/informal del candidato y emparejarlas con las vacantes. |
| **Reconocimiento de voz (ASR)** | Modelos de código abierto (ej. Whisper) | Permitir que personas con barreras de escritura puedan crear su perfil hablando por nota de voz. |
| **Anonimización de datos** | Técnicas de *Named Entity Recognition* (NER) | Detectar y ocultar automáticamente nombres, direcciones, fechas de nacimiento y datos sensibles antes de mostrar el perfil a RRHH. |

## Desafíos y limitaciones
Toda solución tecnológica en Recursos Humanos debe manejarse con extrema responsabilidad ética. Este proyecto **no** resuelve lo siguiente y debe contemplar estas limitaciones:

* **Sesgos algorítmicos heredados:** Si la IA se entrena con datos históricos de contratación, podría reproducir prejuicios existentes. Se requerirán auditorías humanas constantes.
* **No sustituye la decisión humana:** La IA solo debe actuar como un asistente de filtrado inicial y orientación; la decisión final de contratar siempre debe ser tomada por una persona.
* **Brecha digital y de conectividad:** En zonas rurales de Paraguay o en ciertos colectivos vulnerables de España, la falta de acceso a internet o dispositivos puede limitar el uso de la herramienta.
* **Protección de datos (Privacidad):** Es fundamental cumplir estrictamente con normativas como el RGPD en Europa y las leyes de protección de datos de Paraguay, garantizando el consentimiento informado.

## ¿Qué sigue?
Para hacer crecer este proyecto en el futuro, los siguientes pasos serían:
1. **Mejorar el prototipo NLP:** Sustituir las reglas de palabras clave de la demo por un modelo de *embeddings* semánticos o un LLM con licencia abierta.
2. **Validación con usuarios reales:** Realizar pruebas con ONG locales dedicadas a la inserción laboral tanto en Paraguay como en España.
3. **Alianzas con formación profesional:** Integrar APIs de plataformas educativas gratuitas para recomendar cursos específicos justo cuando la IA detecta una brecha de habilidades.

## Agradecimientos
* Inspirado en los contenidos del curso **Elements of AI / Building AI** de la Universidad de Helsinki y Reaktor Innovations.
* Referencia de datos abiertos: Clasificación Europea de Capacidades, Competencias, Cualificaciones y Ocupaciones ([ESCO](https://esco.ec.europa.eu/)).
* Idea desarrollada con fines de impacto social y mejora de la empleabilidad en Iberoamérica.
