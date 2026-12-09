---
title: "4. Modelo Kolm3na"
description: "4. Modelo Kolm3na — Más Carbono, Menos Silicio (Cuaderno uno), Freddy V. Grey."
---

# CAPITULO 4: MODELO KOLM3NA

!!! tip "Atlas Kolm3na de Complejidad Cibernética"
    Índice KCRCI por país en un globo interactivo (NCSI, ITU GCI 2024, CISA KEV y Cloudflare): [abrir el Atlas Kolm3na](https://fgreyv.github.io/kolm3na-atlas/). Proyecto aparte del laboratorio informal 0rnitorrinco Labs.

## Capacidades ciber resilientes

El modelo Kolm3na tiene 7 fases, y para cada una sugeriré controles específicos basados en los estándares mencionados (ISO 27001/27002, ISO 27005, ISO 22301, NIST CSF, CIS 20 Critical Security Controls, Secure Controls Framework - SCF), alineados con su enfoque agnóstico, basado en activos, multinormativo y progresivo. Los controles se seleccionan para reflejar los objetivos de cada fase y avanzar en madurez. 

![Representación gráfica de modelo Kolm3na (2025)](assets/img/fig-028-p305.png){ loading=lazy }

<p class="caption" markdown>Representación gráfica de modelo Kolm3na (2025)</p>

### Alma del modelo Kolm3na, construcción y maduración de la ciber resiliencia

El modelo Kolm3na, se concibe como un modelo sistémico-sistémico-sistémico que interconecta las dimensiones personales (individuos), organizacionales (procesos, estructuras) y estatales (marcos normativos, entorno global), con un propósito central de construir y madurar la ciber resiliencia. Esta resiliencia no solo implica sobrevivir a las amenazas del entorno ciberseguridad, sino prosperar frente a ellas, transformando la incertidumbre en una ventaja estratégica. 

El modelo identifica cuatro capacidades esenciales para lograr este propósito: robustecimiento, adaptabilidad, conservación y antifragilidad. Estas capacidades, inspiradas en los sistemas físicos (criticalidad, modularidad, redundancia, degeneración) y biológicos (resistencia estructural, evolución adaptativa, homeostasis) y en las ciencias de la complejidad, se desarrollan y trabajan a través de las siete fases y sus controles asociados. Además, la antifragilidad, según la definición de Nassim Nicholas Taleb (2012), se incorpora como la capacidad de beneficiarse de la incertidumbre, los “cisnes negros” (eventos impredecibles de alto impacto) y el caos, fortaleciendo la organización más allá de la mera resistencia o recuperación. A continuación procederemos a describir cada una de las capacidades ciber resilientes. 

### Robustecimiento

Capacidad de resistir perturbaciones externas sin colapsar, fortaleciendo las estructuras internas (tecnológicas, humanas) para soportar impactos iniciales (ejemplo: ataques básicos como phishing o malware). Se basa en sistemas físicos robustos (ejemplo: materiales que resisten tensión).  

El robustecimiento es la capacidad de hacer que los sistemas, procesos y personas sean más fuertes y resistentes frente a amenazas conocidas y predecibles. En ciberseguridad, esto significa construir defensas que soporten ataques básicos sin colapsar, como un servidor con parches actualizados que resiste un malware común o una contraseña fuerte que detiene un intento de fuerza bruta. Es la “armadura inicial” que reduce la probabilidad de que un ataque tenga éxito. Fundamentos: 

- Inspirado en Nassim Nicholas Taleb (2012): En su libro Antifragile, Taleb describe el robustecimiento como la resistencia a choques conocidos, un paso previo a mejorar con el caos.  
- Relación con ISO 27001 y CIS Controls: Controles básicos como parches (CIS Control 4) o autenticación (ISO 27001 A.9.4.2) son ejemplos prácticos.  
- En Kolm3na: Es la base que se construye en las primeras fases para soportar riesgos iniciales. 

Gran parte de las practicas y controles actuales en ciberseguridad estan enfocadas en obtener robustez, la generación de estructura o la formalizaciones de estructuras, como funciones, roles y políticas apuntan a otorgar robustez. Hay que considerar que la robustez otorga rigidez en un entendimiento sistemico (Kauffman, 1993; Yaneer Bar-Yam, 2004), esto quiere decir, que empresas demasiadas burocráticas son más robuztas pero por otro lado pierden flexibilidad, ejemplo de estos son las empresas del sector público o empresas que han iniciado como parte de una institución pública y que luego se privatizan, el donde los niveles de burocracia disminuye la capacidad de respuesta frente a nuevas situaciones o emergencias. 

### Adaptabilidad

Capacidad de ajustar dinámicamente las respuestas internas frente a cambios en el entorno, permitiendo flexibilidad y evolución (ejemplo: ajustar controles ante nuevas tácticas T1110). Inspirada en la plasticidad biológica (ejemplo: adaptación evolutiva). 

La adaptabilidad es la capacidad de ajustar rápidamente las defensas ante cambios en las amenazas o el entorno. En ciberseguridad, esto significa responder a nuevas tácticas (ejemplo: un phishing más sofisticado) o incidentes inesperados (ejemplo: fallo en un servidor crítico) con medidas dinámicas, como reconfigurar un firewall o aislar una red comprometida. Es la “flexibilidad” que mantiene la seguridad frente a lo impredecible. Fundamentos: 

- Inspirado en Carlos Gershenson (2007): En sistemas complejos, la adaptabilidad surge de ajustes constantes basados en retroalimentación (ejemplo: detectar y bloquear).  
- Relación con NIST CSF PR.IP-9: Planes que se actualizan tras incidentes.  
- En Kolm3na: Crece con cada fase al añadir opciones de respuesta.

### Conservación

Capacidad de mantener funciones esenciales y estructuras críticas frente a perturbaciones, asegurando continuidad operativa (ejemplo: proteger datos clave durante un ataque). Refleja la homeostasis biológica (ejemplo: regulación interna del cuerpo). 

La conservación es la capacidad de mantener las funciones esenciales —como operaciones críticas o datos clave— funcionando incluso durante un ataque. En ciberseguridad, esto significa que un banco sigue procesando pagos aunque un servidor esté comprometido, gracias a backups o redundancia. Es el “núcleo vital” que asegura continuidad. Fundamentos: 

- Inspirado en Varela, Maturana y Dávila (1992, 2011): Conservar lo esencial (ejemplo: operaciones) permite sobrevivir al cambio. Todo sistema se transforma en función de lo que se conserva. 
- Relación con ISO 27001 - ISO 22301: Activos Críticos, Continuidad del negocio (BIA, RTO).  
- En Kolm3na: Se integra la constante de conservación que representa cuánto se protege lo crítico en cada fase. 

La conservación es la base del modelo y se integra en el modelo como una constante. Como lo hemos indicado la identificación de lo más valioso, lo crítico, las goyas de la corona es una practica base o fundamental para construir ciberseguridad. Lo que hace el modelo es explicitar ésta conservación, por ejemplo, en la práctica en muchas organizaciones hemos identificado la no relevancia de la conservación, se prefiere implementar otras prácticas en función de la identificación de lo más crítico. El modelo aborda éste punto desde el entendimiento del negocio, de entender que lo relevante es identificar la cadena de valor, los procesos relacionados, los activos que viven en esos procesos, la tecnología relacionada y los flujos de información. 

### Antifragilidad

La Antifragilidad es aquella capacidad de mejorar y fortalecerse ante el estrés, la incertidumbre y los cisnes negros, beneficiándose del caos (ejemplo: aprender de un ataque T1547, T1033, T1190 para prevenir futuros). Según Taleb, va más allá de la resiliencia, prosperando en entornos impredecibles. Para efectos de éste modelo y en base a lo indicado por Gershenson, la antifragilidad hace parte de la resiliencia. 

Los sistemas adaptativos complejos (CAS) se mueven entre la robustez y la adaptación, entre la rigidez y la flexibilidad, y al equilibrio entre estos se le conoce como criticalidad. Por otro lado, el trabajar la capacidad antifrágil requiere que la organización provéa de los espacios para que se produzcan accidentes. Es decir, la organización debe gestionar para que ocurran incidentes. 

La antifragilidad es la capacidad de no solo resistir o recuperarse, sino mejorar tras un ataque. En ciberseguridad, esto significa aprender de un incidente (ejemplo: un phishing detectado entrena a empleados) para prevenir otros similares, como un músculo que crece con ejercicio. Es el “superpoder” que hace a la organización más fuerte con cada desafío. Fundamentos: 

- Inspirado en Taleb (2012): Sistemas antifrágiles prosperan en el caos.
- Relación con NIST CSF RS.AN-1: Análisis post-incidente genera mejoras.  
- En Kolm3na: Fa y  Lr miden aprendizaje y crecimiento.

## Modelo Kolm3na – descripción y fases

El modelo Kolm3na, es un marco teórico-práctico exhaustivo y multidimensional diseñado para construir y madurar la ciber resiliencia en organizaciones enfrentadas a un entorno de ciberseguridad caracterizado por su alta complejidad, incertidumbre y dinamismo. Inspirado en la estructura de una colmena, donde cada celda contribuye al bienestar colectivo mediante interacciones coordinadas, Kolm3na refleja un enfoque sistémico que trasciende las soluciones técnicas aisladas para integrar tres dimensiones interdependientes:  

- Dimensión Personal: Las capacidades, conocimientos y comportamientos de los individuos dentro de la organización (empleados, administradores, líderes).  
- Dimensión Organizacional: Los procesos operativos, estructuras tecnológicas, políticas internas y dinámicas de gestión que sostienen la entidad.  
- Dimensión Estatal: El contexto normativo (ejemplo: GDPR, ISO 27001), las regulaciones locales e internacionales, y las tendencias globales que enmarcan las operaciones. 

El propósito central del modelo es transformar a la organización en un sistema adaptativo complejo capaz de no solo resistir las perturbaciones del entorno ciberseguridad, sino de evolucionar y prosperar frente a ellas, alcanzando un estado de madurez óptimo según el Capability Maturity Model Integration (CMMI), desde un nivel 1 (reactivo, anticipación 10%) hasta un nivel 5 (optimizado, anticipación 95%). Este entorno ciberseguridad se caracteriza por una variedad externa (Ventorno) estimada en ≈10<sup>7</sup> estados posibles, resultado de múltiples factores:  

- Diversidad de amenazas: Ataques conocidos (phishing, malware) y emergentes (ransomware, APTs).  
- Velocidad de evolución: Nuevas tácticas (ejemplo: T1566 - Phishing, MITRE ATT&CK) surgen en días o semanas.  
- Interconexión global: Redes distribuidas, nube (AWS, Azure), y dispositivos IoT amplifican la superficie de ataque.  
- Incertidumbre inherente: Eventos impredecibles como ataques zero-day o “cisnes negros” (Taleb, 2012). 

En contraste, una organización típica inicia con una variedad interna (Vorg) limitada, aproximadamente 10<sup>3</sup> estados, lo que genera una asimetría significativa que favorece al entorno y somete a la organización a una posición reactiva y vulnerable. Kolm3na aborda esta brecha mediante un proceso estructurado en siete fases progresivas, cada una diseñada para incrementar exponencialmente Vorg hasta igualar o superar Ventorno, logrando una resiliencia que trasciende la mera resistencia para convertirse en una ventaja estratégica. 

### Fundamento sistémico y multidimensional

Kolm3na adopta un enfoque holístico, y hologramático, que considera la organización como un sistema adaptativo complejo, no autopoiético, siguiendo las distinciones de Maturana y Varela (1992). En la autopoiesis, propia de sistemas biológicos cerrados a nivel molecular (ejemplo: células), el resultado del proceso es el mismo proceso (autoproducción, como el metabolismo). Sin embargo, en organizaciones —sistemas abiertos— el resultado (ejemplo: un producto, servicio o decisión) no es el proceso que lo genera, sino una consecuencia de interacciones dinámicas con el entorno. Por ello, Kolm3na enfatiza la conservación de dinámicas estructurales (propósito, valores, operatividad) como base para la transformación, un principio clave de la biología-cultural de Maturana y Dávila (2011). Estas dinámicas conservadas guían el cambio, asegurando que la organización evolucione sin perder su identidad funcional. 

### Marco teórico interdisciplinario

Kolm3na integra aportes de múltiples autores para abordar la complejidad ciberseguridad:  

- W. Ross Ashby (1956): La Ley de la Variedad Requerida postula que la variedad interna (Vorg) debe ser igual o mayor a la variedad externa (Ventorno) para un control efectivo. En ciberseguridad, esto significa aumentar Vorg desde 10<sup>3</sup> hasta 10<sup>7</sup>mediante controles y capacidades (Ashby, 1956).  
- Nassim Nicholas Taleb (2012): La antifragilidad transforma la incertidumbre en una oportunidad, permitiendo que la organización no solo resista, sino que prospere frente a eventos impredecibles como ataques avanzados (Taleb, 2012).  
- Carlos Gershenson (2007): Desde las ciencias de la complejidad, la autoorganización y la emergencia potencian la robustez y la adaptación mediante interacciones dinámicas, cuantificadas por entropía (H) y tasas de aprendizaje (Lr) (Gershenson, 2007).  
- Dave Snowden (2007): El marco Cynefin clasifica las amenazas en dominios Simple (reglas claras), Complicado (análisis experto), Complejo (emergencia experimental) y Caótico (acción inmediata), guiando estrategias diferenciadas para cada fase (Snowden & Boone, 2007).  
- Otto Scharmer (2007): La Teoría U propone un proceso transformacional en cinco movimientos (co-iniciación, co-sensación, presencing, co-creación, co-evolución), liderando desde el futuro emergente para co-crear resiliencia colectiva (Scharmer, 2007).  
- Francisco Varela, Humberto Maturana y Ximena Dávila (1992, 2011): La biología del conocer y la biología-cultural resaltan que las organizaciones, como sistemas adaptativos complejos, no son autopoiéticas (cerradas molecularmente), sino abiertas, donde la conservación de dinámicas estructurales (propósito, cultura) es más relevante que el cambio mismo. Lo que se conserva guía la transformación, a diferencia de enfocarse solo en lo que cambia (Maturana & Varela, 1992; Dávila & Maturana, 2011). 

### Estructura en siete fases progresivas

El modelo se desarrolla en siete fases, cada una con objetivos específicos, controles detallados y un incremento progresivo de Vorg:  

- Fase 1: Entendimiento del Negocio: V<sub>org</sub> ≈ 10<sup>4</sup>, CMMI 1, robustecimiento inicial.  
- Fase 2: Análisis Dinámico del Riesgo: V<sub>org</sub> ≈ 10<sup>5</sup>, CMMI 2, robustecimiento y adaptabilidad.  
- Fase 3: Definición del Ambiente de Control y Estructura de Gobierno: V<sub>org</sub> ≈ 5x10<sup>5</sup>, CMMI 3, conservación estructural.  
- Fase 4: Implementación de Controles Higiénicos: V<sub>org</sub> ≈ 10<sup>6</sup>, CMMI 3, robustecimiento práctico.  
- Fase 5: Implementación de Controles Basales-Medios:  V<sub>org</sub> ≈ 5×10<sup>6</sup>, CMMI 4, adaptabilidad y conservación.  
- Fase 6: Implementación de Controles Avanzados-Ciber Resilientes: V<sub>org</sub> ≈ 8×10<sup>6</sup>, CMMI 5, antifragilidad técnica.  
- Fase 7: Transformando la Cultura de Ciberseguridad: V<sub>org</sub> ≥ 10<sup>7</sup>, CMMI 5, antifragilidad cultural. 

## Fase 1 - Entendimiento del Negocio

### Objetivo Específico

Identificar los activos críticos y el propósito organizacional alcanzando una cobertura mínima del 90% de los elementos esenciales que sustentan la operación y la misión de la organización. Esto incluye hardware (servidores, estaciones), software (CRM, bases de datos), datos sensibles (clientes, financieros) y el propósito que define la identidad organizacional (ejemplo: “garantizar continuidad y confianza”). 

### Contribución a la Ciber Resiliencia

Esta fase establece la base inicial de la ciber resiliencia al proporcionar una comprensión estructurada y detallada del sistema organizacional, permitiendo resistir impactos básicos como accesos no autorizados o malware simple (anticipación inicial 10%, disponibilidad operativa &gt; 90% bajo amenazas básicas). Alcanza un nivel de madurez CMMI 1 (reactivo), sentando las bases para las fases posteriores al definir lo que debe conservarse y robustecerse frente a un entorno de variedad limitada pero presente. Además proporciona una evaluación más precisa de la ciber resiliencia mediante un índice de resiliencia (R<sub>index</sub>) basado en la variedad requerida. 

### Aportes Teóricos

- W. Ross Ashby (Ley de la Variedad Requerida): Ashby (1956) postula que la variedad interna (V<sub>org</sub>) debe ser suficiente para controlar las perturbaciones externas iniciales (V<sub>entorno</sub>). En esta fase, la identificación de activos y propósito inicia V<sub>org</sub> con una variedad mínima necesaria para gestionar riesgos básicos (ejemplo: accesos no autorizados), pasando de un estado caótico (≈ 10<sup>3</sup>) a una base estructurada (≈ 10<sup>4</sup>). 
- Nassim Nicholas Taleb (Antifragilidad): Taleb (2012) describe el robustecimiento como la capacidad de resistir shocks conocidos sin colapsar. Aquí, identificar activos críticos robustece la organización frente a eventos predecibles (ejemplo: phishing básico), preparando el terreno para futuros desafíos antifrágiles. 
- Carlos Gershenson (Ciencias de la Complejidad): Gershenson (2007) destaca que la autoorganización surge de las interacciones entre componentes. La identificación detallada de activos y sus relaciones con el entorno (medida por la información mutua I<sub>m</sub>) genera una estructura emergente que robustece V<sub>org</sub>, iniciando un sistema adaptativo complejo. 
- Dave Snowden (Cynefin - Simple): Snowden y Boone (2007) clasifican esta etapa en el dominio Simple, donde las relaciones causa-efecto son claras y predecibles (ejemplo: “si identificamos servidores, podemos protegerlos”). El enfoque “Sentir-Categorizar-Responder” guía la categorización inicial de activos, estableciendo reglas básicas para la resiliencia. 
- Otto Scharmer (Teoría U - Co-iniciación): Scharmer (2007) propone la co-iniciación como el primer movimiento para alinear a los actores clave (empleados, TI, dirección) bajo un propósito común. Suspender juicios previos y construir una visión compartida robustece la base organizacional, iniciando el proceso transformacional en U. 
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biología del Conocer y Biología-Cultural): Maturana y Varela (1992) aclaran que la autopoiesis, como autoproducción donde el proceso produce el mismo proceso (ejemplo: metabolismo celular), es exclusiva de sistemas biológicos cerrados a nivel molecular. Las organizaciones, como sistemas adaptativos complejos abiertos, no son autopoiéticas, ya que sus productos (ejemplo: servicios bancarios) no son el proceso que los genera. Dávila y Maturana (2011) enfatizan que en estos sistemas lo que se conserva (ejemplo: propósito organizacional, continuidad operativa) es más relevante que lo que cambia, guiando la transformación adaptativa. Esta fase conserva el propósito como dinámica estructural clave, definiendo lo que la organización debe proteger para evolucionar. 

### Controles Asociados

Identificar la cadena de valor, el propósito organizacional, riesgos clave y nivel de madurez, desde una perspectiva sistémica. Controles sugeridos: 

- Inspirado en ISO 27001 A.5.1.1 - Políticas de seguridad de la información: Establecer una política inicial que alinee la seguridad con los objetivos del negocio, basada en la cadena de valor. 
- Inspirado en NIST CSF ID.AM-1 - Inventario de activos físicos: Identificar dispositivos y sistemas críticos (hardware) que soportan los procesos clave. 
- Inspirado en CIS Control 1 - Inventario y control de activos de hardware: Crear un inventario inicial de dispositivos para entender la infraestructura que sostiene la cadena de valor. 
- Inspirado en ISO 22301 4.1 - Comprensión de la organización y su contexto: Analizar el contexto interno/externo (regulaciones, riesgos financieros, operacionales, tecnológicos) para definir el propósito y lo que se conserva. La comprensión que se busca es entender el proyecto común que tiene la organización, el propósito organizacional. 
- Inspirado en SCF 101 - Establecimiento del alcance del programa de seguridad: Delimitar los procesos críticos y activos que serán protegidos, basado en entrevistas sistémicas. 

Descripción: Estos controles aseguran que se mapeen los activos y procesos críticos (cadena de valor) y se comprenda el propósito organizacional desde un enfoque adaptativo complejo, sentando las bases para evaluar riesgos y madurez. 

## Fase 2 - Análisis Dinámico del Riesgo

### Objetivo Específico

Cuantificar los riesgos inherentes y residuales asociados a los activos críticos identificados en la Fase 1, alcanzando una cobertura mínima del 90% de los riesgos identificados y un número de riesgos únicos (Nu) superior a 25. Este análisis evalúa amenazas (ejemplo: phishing T1566, fuerza bruta T1110 según MITRE ATT&CK), vulnerabilidades (ejemplo: A01:2021 - Broken Access Control de OWASP Top 10), impactos financieros y probabilidades, integrando el método de Monte Carlo para modelar la no linealidad, incertidumbre y dependencias dinámicas en la determinación del riesgo y la ciber resiliencia. El objetivo es generar un perfil de riesgo dinámico basado en simulaciones probabilísticas que priorice esfuerzos, adapte respuestas y refleje la complejidad real del entorno ciberseguridad. 

### Contribución a la Ciber Resiliencia

La Fase 2 eleva la tasa de detección de riesgos del 10% (Fase 1) al 50% y reduce el tiempo de recuperación objetivo (RTO) a menos de 12 horas para incidentes básicos, alcanzando un nivel CMMI 2 (estructurado). Con Monte Carlo, se potencia el robustecimiento y la adaptabilidad al modelar riesgos no lineales y escenarios extremos. Además proporciona una evaluación más precisa de la ciber resiliencia mediante un índice de resiliencia (R<sub>index</sub>) basado en la variedad requerida. 

### Aportes Teóricos

- W. Ross Ashby (Ley de la Variedad Requerida): Ashby (1956) exige que V<sub>org</sub> ≥ V<sub>entorno</sub> para un control efectivo. Monte Carlo amplía V<sub>org</sub> a 10<sup>5</sup> mediante simulaciones, robusteciendo la percepción frente a amenazas como T1110. 
- Nassim Nicholas Taleb (Antifragilidad): Taleb (2012) destaca la preparación para cisnes negros. Monte Carlo modela eventos raros, fortaleciendo la base para antifragilidad futura. 
- Carlos Gershenson (Ciencias de la Complejidad): Gershenson (2007) usa entropía (H) para incertidumbre. Monte Carlo calcula H<sub>sim</sub> desde distribuciones, capturando no linealidad emergente. 
- Dave Snowden (Cynefin - Complicado): Snowden y Boone (2007) clasifican esta fase como Complicado, requiriendo análisis experto. Monte Carlo enriquece este análisis con simulaciones probabilísticas. 
- Otto Scharmer (Teoría U - Co-sensación): Scharmer (2007) aboga por captar patrones emergentes. Monte Carlo simula estas dinámicas, adaptando la percepción colectiva. 
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biología del Conocer y Biología-Cultural): Maturana y Varela (1992) diferencian sistemas adaptativos complejos de la autopoiesis. Dávila y Maturana (2011) resaltan la conservación (ejemplo: comprensión operativa) como guía de la transformación. Monte Carlo conserva esta dinámica al modelar riesgos no lineales sin alterar la estructura esencial. 

### Inclusión de método de Monte Carlo

El método de Monte Carlo (Metropolis & Ulam, 1949) utiliza muestreo aleatorio para modelar sistemas con incertidumbre y no linealidad. Fundamento: Genera N<sub>sim</sub>=10,000 iteraciones basadas en distribuciones de probabilidad para P (probabilidad) y I (impacto). 

### Controles Asociados

Identificar y cuantificar riesgos inherentes y residuales en seguridad de la información y ciber resiliencia. Controles sugeridos: 

- Inspirado en ISO 27005 8.2 - Identificación del riesgo: Identificar amenazas, vulnerabilidades y activos críticos, usando un enfoque estructurado. 
- Inspirado en NIST CSF ID.RA-1 - Identificación de riesgos de activos: Catalogar vulnerabilidades y amenazas asociadas a los activos identificados en Fase 1. 
- Inspirado en CIS Control 4 - Evaluación y corrección continua de vulnerabilidades: Escanear sistemas para cuantificar vulnerabilidades técnicas. 
- Inspirado en ISO 27001 A.12.6.1 - Gestión de vulnerabilidades técnicas: Evaluar y priorizar vulnerabilidades en función de su impacto en activos críticos. 
- Inspirado en SCF 401 - Análisis de riesgo cuantitativo: Cuantificar probabilidad e impacto (riesgo inherente) y ajustar con la madurez del control (riesgo residual). 

Descripción: Estos controles permiten calcular el riesgo inherente (valor del activo × vulnerabilidad × amenaza) y el residual (incorporando la efectividad de controles existentes), guiando la priorización de medidas en fases posteriores. 

## Fase 3 - Definición del Ambiente de Control y Estructura de Gobierno

### Objetivo Específico

Diseñar y establecer un ambiente de control estructurado y una estructura de gobierno que sirvan como base para la gestión de riesgos identificados en la Fase 2, alcanzando un número mínimo de 10 KPIs definidos con una alineación normativa y operativa superior al 95%. Este ambiente incluye la definición de políticas, roles, responsabilidades, métricas y procesos de monitoreo alineados con estándares internacionales (ejemplo: ISO 27001:2013, NIST CSF, CIS Controls), asegurando la conservación de las dinámicas esenciales de la organización (propósito, operatividad) mientras se robustece la gobernanza frente a un entorno ciberseguridad complejo. 

### Contribución a la Ciber Resiliencia

La Fase 3 fortalece la capacidad de la organización para anticipar y gestionar riesgos, elevando la tasa de anticipación del 50% (Fase 2) al 70% y reduciendo el tiempo de recuperación objetivo (RTO) a menos de 8 horas para incidentes moderados (ejemplo: ataques dirigidos de complejidad media). Alcanza un nivel de madurez CMMI 3 (definido), consolidando el robustecimiento y la conservación mediante un marco estruturado que asegura la continuidad operativa y prepara a la organización para controles más avanzados en fases posteriores. Además proporciona una evaluación más precisa de la ciber resiliencia mediante un índice de resiliencia (R<sub>index</sub>) basado en la variedad requerida. 

### Aportes Teóricos

- W. Ross Ashby (Ley de la Variedad Requerida): Ashby (1956) postula que V<sub>org</sub> debe estructurarse para controlar V<sub>entorno</sub> de manera eficiente. Esta fase incrementa V<sub>org</sub> de 10<sup>5</sup> a 5×10<sup>5</sup> al definir un ambiente de control que conserva funciones críticas frente a riesgos moderados (ejemplo: T1190 - Exploit Public-Facing Application). 
- Nassim Nicholas Taleb (Antifragilidad): Taleb (2012) señala que la conservación de estructuras robustas es un paso previo a la antifragilidad. Aquí, las políticas y KPIs conservan la estabilidad operativa, preparando la organización para beneficiarse de futuros eventos disruptivos. 
- Carlos Gershenson (Ciencias de la Complejidad): Gershenson (2007) destaca que la complejidad (C) de un sistema autoorganizado surge de interacciones estructuradas. La definición de controles y métricas genera una complejidad gobernada que robustece V<sub>org</sub>, conservando dinámicas esenciales mediante retroalimentación. 
- Dave Snowden (Cynefin - Complicado): Snowden y Boone (2007) clasifican esta fase en el dominio Complicado, donde las relaciones causa-efecto requieren análisis experto (ejemplo: diseñar KPIs para T1110). El enfoque “Sentir-Analizar-Responder” guía la estructuración del ambiente de control. 
- Otto Scharmer (Teoría U - Presencing): Scharmer (2007) describe el presencing como una conexión profunda con la visión interna del sistema. Esta fase reflexiona sobre riesgos y propósito para diseñar controles alineados, conservando la identidad organizacional mientras se proyecta hacia la resiliencia. 
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biología del Conocer y Biología-Cultural): Maturana y Varela (1992) diferencian sistemas adaptativos complejos de la autopoiesis, enfatizando interacciones abiertas. Dávila y Maturana (2011) subrayan que la conservación de dinámicas estructurales (ejemplo: continuidad operativa, propósito) es más relevante que el cambio. Esta fase conserva estas dinámicas como base para la gobernanza, estructurando la transformación adaptativa. 

### Controles Asociados

Seleccionar, validar e iniciar la implementación de un ambiente de control multinormativo con métricas. Controles sugeridos: 

- Inspirado en ISO 27001 A.5.1.2 - Revisión de políticas de seguridad: Validar políticas alineadas con riesgos y regulaciones (ejemplo: GDPR). 
- Inspirado en NIST CSF PR.AT-1 - Conciencia y entrenamiento: Establecer un marco de gobierno que incluya capacitación inicial para roles clave. 
- Inspirado en CIS Control 6 - Gestión de registros de auditoría: Configurar monitoreo básico para derivar métricas de control (ejemplo: intentos de acceso fallidos). 
- Inspirado en ISO 22301 7.2 - Competencia: Definir roles y responsabilidades en la estructura de gobierno para la continuidad y seguridad. 
- Inspirado en SCF 201 - Definición de métricas de cumplimiento: Establecer indicadores como % de controles implementados o tiempo de mitigación de riesgos. 

Descripción: Estos controles crean un ambiente de gobierno flexible (usando SCF como base) que integra estándares como ISO, NIST y CIS, con métricas para medir eficacia y cumplimiento. 

## Fase 4 - Implementación de Controles Higiénicos

### Objetivo Específico

Implementar controles higiénicos básicos esenciales para mitigar riesgos comunes identificados en la Fase 2 (meta: reducir vulnerabilidades críticas en un 80%), estableciendo una postura mínima de seguridad que proteja la cadena de valor y el propósito organizacional definidos en la Fase 1, con una disponibilidad operativa superior al 95% frente a amenazas básicas (ejemplo: phishing T1566, malware simple T1190 según MITRE ATT&CK). Esta fase incluye la aplicación de estándares como CIS Controls, ISO 27001:2013, y NIST CSF, asegurando el robustecimiento y la conservación de las dinámicas esenciales frente a un entorno ciberseguridad de complejidad inicial. 

### Contribución a la Ciber Resiliencia

La Fase 4 fortalece la capacidad de la organización para resistir y mitigar amenazas básicas, consolidando una tasa de incidentes prevenibles del 60% (desde 30% en Fase 3) y manteniendo el tiempo de recuperación objetivo (RTO) menor a 8 horas para incidentes simples. Alcanza un nivel de madurez CMMI 3 (definido), potenciando el robustecimiento y la conservación al establecer una línea base de seguridad que protege activos críticos (ejemplo: CRM, servidores AWS), sentando las bases para controles más avanzados en fases posteriores. En otras palabras, reduce riesgos básicos (tasa de incidentes prevenibles sube de 30% a 60%), permite soportar amenazas iniciales (disponibilidad &gt; 95% durante ataques simples), mejora la recuperación (RTO &lt; 8 horas en el 85% de casos), y anticipa riesgos (tasa de detección sube de 50% a 70%), consolidando una base resiliente para madurar hacia controles más avanzados. Además proporciona una evaluación más precisa de la ciber resiliencia mediante un índice de resiliencia (R<sub>index</sub>) basado en la variedad requerida. 

### Aportes Teóricos

- W. Ross Ashby (Ley de la Variedad Requerida): Ashby (1956) exige que V<sub>org</sub> controle V<sub>entorno</sub> básica. Esta fase incrementa V<sub>org</sub> de 5×10<sup>5</sup>a 10<sup>6</sup>al implementar controles que reducen la variedad externa efectiva (ejemplo: cerrar puertos expuestos), robusteciendo la estructura organizacional. 
- Nassim Nicholas Taleb (Antifragilidad): Taleb (2012) considera el robustecimiento como resistencia inicial. Los controles higiénicos protegen contra riesgos conocidos (ejemplo: malware), preparando la organización para eventos más complejos. 
- Carlos Gershenson (Ciencias de la Complejidad): Gershenson (2007) destaca que reglas simples generan orden emergente. Los controles higiénicos (ejemplo: parcheo) robustecen V<sub>org</sub> mediante una complejidad básica (R), conservando operatividad. 
- Dave Snowden (Cynefin - Simple a Complicado): Snowden y Boone (2007) ubican esta fase en una transición del dominio Simple (reglas claras, como cerrar puertos) al Complicado (configuraciones expertas). El enfoque “Sentir-Categorizar/Analizar-Responder” guía la implementación práctica. 
- Otto Scharmer (Teoría U - Presencing): Scharmer (2007) aboga por una visión interna proyectada. Esta fase implementa controles desde la reflexión sobre riesgos y propósito, conservando la estabilidad operativa. 
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biología del Conocer y Biología-Cultural): Maturana y Varela (1992) diferencian sistemas adaptativos complejos de la autopoiesis. Dávila y Maturana (2011) resaltan la conservación como guía. Los controles higiénicos conservan la operatividad y el propósito (ejemplo: continuidad), robusteciendo el sistema frente a amenazas iniciales. 

### Controles Asociados

Implementar controles básicos esenciales para gestionar riesgos iniciales. Controles sugeridos: 

- Inspirado en CIS Control 2 - Inventario y control de software: Asegurar que solo software autorizado esté en uso, reduciendo vulnerabilidades. 
- Inspirado en ISO 27001 A.12.1.2 - Control de cambios: Gestionar configuraciones seguras en sistemas críticos. 
- Inspirado en NIST CSF PR.AC-1 - Identidades y credenciales: Implementar autenticación básica y control de acceso (ejemplo: contraseñas seguras). 
- Inspirado en CIS Control 5 - Configuración segura de dispositivos: Aplicar configuraciones estándar (ejemplo: deshabilitar servicios innecesarios). 
- Inspirado en SCF 301 - Monitoreo básico de seguridad: Establecer alertas simples para detectar incidentes comunes (ejemplo: intentos de login sospechosos). 

Descripción: Estos controles higiénicos (inspirados en CIS y NIST) mitigan riesgos básicos, asegurando una postura mínima de seguridad antes de avanzar a controles más complejos. 

## Fase 5 - Implementación de Controles Basales-Medios

### Objetivo Específico

Implementar controles basales-medios para mitigar riesgos moderados identificados en la Fase 2 (meta: reducir riesgos residuales en un 70%), asumiendo una cobertura de controles higiénicos de la Fase 4 superior al 95%. Estos controles abordan amenazas de complejidad media (ejemplo: fuerza bruta T1110, inyección A03:2021 según MITRE ATT&CK y OWASP Top 10), mejorando la seguridad de la información, ciberseguridad, continuidad del negocio y gestión de incidentes, con un tiempo de recuperación objetivo (RTO) menor a 6 horas y una disponibilidad operativa superior al 97% bajo ataques moderados. Se basa en estándares como ISO 27001:2013, NIST CSF, CIS Controls, ISO 22301:2012, y SCF, fortaleciendo la adaptabilidad y conservación de dinámicas organizacionales. 

### Contribución a la Ciber Resiliencia

La Fase 5 eleva la tasa de incidentes prevenibles del 60% (Fase 4) al 80%, incrementa la tasa de anticipación al 85%, y consolida un nivel de madurez CMMI 4 (cuantitativamente gestionado). Potencia la adaptabilidad al responder dinámicamente a amenazas moderadas y conserva la continuidad operativa, preparando a la organización para soportar ataques más complejos en fases posteriores. En otras palabras, mitiga amenazas moderadas (tasa de incidentes prevenibles sube de 60% a 80%), permite soportar ataques más complejos (disponibilidad &gt; 97% durante incidentes como fuerza bruta), mejora la recuperación (RTO &lt; 6 horas en el 90% de casos), y anticipa riesgos (tasa de detección sube de 70% a 85%), consolidando una postura resiliente para avanzar hacia controles avanzados. Además proporciona una evaluación más precisa de la ciber resiliencia mediante un índice de resiliencia (R<sub>index</sub>) basado en la variedad requerida. 

### Aportes Teóricos

- W. Ross Ashby (Ley de la Variedad Requerida): Ashby (1956) exige que V<sub>org</sub> controle V<sub>entorno</sub> de complejidad media. Esta fase incrementa V<sub>org</sub> de 10<sup>6</sup> a 5×10<sup>6</sup>al implementar controles que mitigan riesgos no lineales (ejemplo: T1110), robusteciendo y adaptando la estructura. 
- Nassim Nicholas Taleb (Antifragilidad): Taleb (2012) ve la conservación como un paso hacia la antifragilidad. Los controles basales-medios conservan funciones críticas frente a estrés moderado, preparando para shocks mayores. 
- Carlos Gershenson (Ciencias de la Complejidad): Gershenson (2007) destaca la adaptabilidad (T<sub>a</sub>) en sistemas complejos. Esta fase ajusta controles dinámicamente (ejemplo: segmentación), aumentando V<sub>org</sub> mediante retroalimentación. 
- Dave Snowden (Cynefin - Complejo): Snowden y Boone (2007) clasifican esta fase en el dominio Complejo, donde las relaciones causa-efecto son emergentes (ejemplo: ataques T1110). El enfoque “Probar-Sentir-Responder” guía la experimentación con controles. 
- Otto Scharmer (Teoría U - Co-creación): Scharmer (2007) describe la co-creación como prototipos emergentes. Esta fase diseña controles colaborativamente, adaptando respuestas desde la reflexión colectiva. 
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biología del Conocer y Biología-Cultural): Maturana y Varela (1992) diferencian sistemas adaptativos complejos. Dávila y Maturana (2011) subrayan la conservación (ejemplo: continuidad) como guía. Los controles conservan operatividad, adaptándose a riesgos moderados. 

### Controles Asociados

Desplegar controles que requieren madurez media, asumiendo controles higiénicos establecidos. Controles sugeridos: 

- Inspirado en ISO 27001 A.12.4.1 - Monitoreo de eventos: Registrar y analizar eventos de seguridad (ejemplo: logs de red). 
- Inspirado en NIST CSF PR.DS-5 - Protección de datos en tránsito: Implementar cifrado para correo y navegación (ejemplo: TLS). 
- Inspirado en CIS Control 7 - Protección de correo y navegadores: Filtrar phishing y sitios maliciosos. 
- Inspirado en ISO 22301 8.4 - Respuesta a incidentes: Crear un plan básico de gestión de incidentes. 
- Inspirado en SCF 501 - Segmentación de red: Separar redes críticas para limitar propagación de ataques. 

Descripción: Estos controles elevan la protección y respuesta a un nivel intermedio, alineándose con la madurez creciente y los riesgos identificados. 

## Fase 6 - Implementación de Controles Avanzados-Ciber Resilientes

### Objetivo Específico

Implementar controles avanzados y resilientes para mitigar amenazas complejas identificadas en la Fase 2 (meta: reducir riesgos residuales en un 90%), asumiendo una cobertura de controles basales-medios de la Fase 5 superior al 95%. Estos controles abordan amenazas sofisticadas (ejemplo: persistencia T1547, ransomware según MITRE ATT&CK), fortaleciendo la proactividad y reactividad con un tiempo de recuperación objetivo (RTO) menor a 4 horas y una disponibilidad operativa superior al 99% bajo ataques avanzados. Se basa en estándares como ISO 27001:2013, NIST CSF, CIS Controls, ISO 22301:2012, SCF, OWASP SAMM, y MITRE Defend, potenciando la adaptabilidad y antifragilidad. 

### Contribución a la Ciber Resiliencia

La Fase 6 eleva la tasa de incidentes prevenibles del 80% (Fase 5) al 95%, incrementa la tasa de anticipación al 90%, y alcanza un nivel de madurez CMMI 5 (optimizado). Fortalece la adaptabilidad y antifragilidad al permitir a la organización no solo resistir, sino mejorar frente a ataques complejos (ejemplo: APTs), consolidando una postura resiliente capaz de soportar y aprender de eventos disruptivos. En otras palabras, mitiga amenazas complejas (tasa de incidentes prevenibles sube de 80% a 95%), permite soportar ataques avanzados (disponibilidad &gt; 99% durante incidentes como APTs), mejora la recuperación (RTO &lt; 4 horas en el 95% de casos), y anticipa riesgos (tasa de detección sube de 85% a 95%), consolidando una organización plenamente resiliente capaz de adaptarse dinámicamente. Además proporciona una evaluación más precisa de la ciber resiliencia mediante un índice de resiliencia (R<sub>index</sub>) basado en la variedad requerida. 

### Aportes Teóricos

- W. Ross Ashby (Ley de la Variedad Requerida): Ashby (1956) exige que V<sub>org</sub> iguale o supere V<sub>entorno</sub> compleja (≈10<sup>7</sup>). Esta fase incrementa V<sub>org</sub> a 8×10<sup>6</sup>con controles avanzados, adaptándose a amenazas sofisticadas (ejemplo: T1547). 
- Nassim Nicholas Taleb (Antifragilidad): Taleb (2012) define la antifragilidad como mejora bajo estrés. Los controles avanzados (ejemplo: threat hunting) convierten eventos caóticos en oportunidades de aprendizaje, potenciando V<sub>org</sub>. 
- Carlos Gershenson (Ciencias de la Complejidad): Gershenson (2007) destaca el aprendizaje (L<sub>r</sub>) en sistemas complejos. Esta fase incrementa V<sub>org</sub> mediante ajustes dinámicos post-evento, fortaleciendo antifragilidad. 
- Dave Snowden (Cynefin - Complejo a Caótico): Snowden y Boone (2007) ubican esta fase entre Complejo (emergencia experimental) y Caótico (acción inmediata). Los enfoques “Probar-Sentir-Responder” y “Actuar-Sentir-Responder” guían la gestión de amenazas como T1547. 
- Otto Scharmer (Teoría U - Co-creación y Co-evolución): Scharmer (2007) describe la co-creación y co-evolución como prototipos escalables. Esta fase co-crea soluciones avanzadas (ejemplo: hunting), evolucionando la resiliencia colectiva. 
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biología del Conocer y Biología-Cultural): Maturana y Varela (1992) ven los sistemas adaptativos como abiertos. Dávila y Maturana (2011) resaltan la conservación como guía. Los controles conservan aprendizaje y continuidad, adaptándose antifrágilmente a caos. 

### Controles Asociados

Implementar controles maduros que otorguen ciber resiliencia mediante prácticas recurrentes y formalizadas. Controles sugeridos: 

- Inspirado en ISO 27001 A.16.1.5 - Respuesta a incidentes: Formalizar un equipo y proceso de respuesta (ejemplo: CERT interno). 
- Inspirado en NIST CSF RS.AN-1 - Análisis de incidentes: Investigar eventos para mejorar defensas. 
- Inspirado en CIS Control 19 - Gestión de respuesta a incidentes: Establecer planes detallados y probados. 
- Inspirado en ISO 22301 8.5 - Continuidad del negocio: Implementar y probar planes de recuperación ante desastres. 
- Inspirado en SCF 601 - Threat hunting: Buscar proactivamente amenazas avanzadas en la red. 

Descripción: Estos controles, basados en redundancia y madurez, aseguran resiliencia frente a amenazas complejas, fortaleciendo la capacidad de recuperación. 

## Fase 7 - Transformando la Cultura de Ciberseguridad

### Objetivo Específico

Desarrollar una cultura de ciberseguridad sostenible que trascienda de lo individual a lo organizacional en un plazo de 90 días hábiles, alcanzando un nivel donde el 90% de los empleados reporten incidentes y el 95% de los procesos sean resilientes, asumiendo una cobertura de controles avanzados de la Fase 6 superior al 95%. Esta fase fomenta la conciencia, capacitación y comunicación frente a amenazas complejas (ejemplo: phishing T1566, vulnerabilidades A01:2021 según MITRE ATT&CK y OWASP Top 10), consolidando una organización antifrágil con un tiempo de recuperación objetivo (RTO) menor a 4 horas y una disponibilidad operativa superior al 99.5% bajo cualquier incidente. Se basa en estándares como ISO 27001:2013, NIST CSF, CIS Controls, ISO 22301:2012, y SCF, fortaleciendo adaptabilidad y antifragilidad cultural. 

### Contribución a la Ciber Resiliencia

La Fase 7 maximiza la tasa de anticipación al 95%, eleva la tasa de incidentes prevenibles al 98%, y consolida un nivel de madurez CMMI 5 (optimizado). Potencia la adaptabilidad, conservación y antifragilidad al involucrar a todos los niveles organizacionales, transformando la cultura en un sistema resiliente que no solo resiste, sino que prospera frente a desafíos ciberseguridad de cualquier magnitud, incluyendo eventos caóticos (ejemplo: ataques zero-day). En otras palabras, Maximiza la anticipación (tasa de detección sube de 85% a 95%), permite soportar amenazas complejas (disponibilidad &gt; 99.5% durante incidentes), asegura recuperación rápida (RTO &lt; 4 horas en el 98% de casos), y fomenta adaptación (tasa de reportes voluntarios &gt; 90%), consolidando una organización plenamente resiliente capaz de evolucionar frente a cualquier amenaza. Además proporciona una evaluación más precisa de la ciber resiliencia mediante un índice de resiliencia (R<sub>index</sub>) basado en la variedad requerida. 

### Aportes Teóricos

- W. Ross Ashby (Ley de la Variedad Requerida): Ashby (1956) exige que
- V<sub>org</sub> ≥ V<sub>entorno</sub> (≈ 10<sup>7</sup>). Esta fase eleva V<sub>org</sub> al integrar la cultura colectiva, adaptándose a toda la variedad externa mediante comportamientos resilientes. 
- Nassim Nicholas Taleb (Antifragilidad): Taleb (2012) define la antifragilidad como mejora bajo caos. La cultura resiliente convierte incidentes en aprendizaje colectivo (ejemplo: reportes post-phishing), maximizando V<sub>org</sub> antifrágilmente. 
- Carlos Gershenson (Ciencias de la Complejidad): Gershenson (2007) destaca la entropía cultural (H<sub>c</sub>) como diversidad de respuestas. Esta fase incrementa mediante interacciones humanas dinámicas, V<sub>org</sub> fortaleciendo antifragilidad. 
- Dave Snowden (Cynefin - Complejo): Snowden y Boone (2007) clasifican esta fase como Complejo, con respuestas emergentes (ejemplo: reportes voluntarios). El enfoque “Probar-Sentir-Responder” guía la transformación cultural experimental. 
- Otto Scharmer (Teoría U - Co-evolución): Scharmer (2007) describe la co-evolución como la escalabilidad de soluciones colectivas. Esta fase transforma la cultura desde la co-creación, evolucionando hacia una resiliencia colectiva. 
- Francisco Varela, Humberto Maturana y Ximena Dávila (Biología del Conocer y Biología-Cultural): Maturana y Varela (1992) ven los sistemas adaptativos como abiertos. Dávila y Maturana (2011) resaltan la conservación (ejemplo: valores, propósito) como guía. La cultura conserva dinámicas esenciales, adaptándose antifrágilmente al caos. 

### Controles Asociados

Desarrollar una cultura de ciberseguridad desde lo particular (individuos) a lo general (organización). Controles sugeridos: 

- Inspirado en ISO 27001 A.7.2.2 - Concientización y entrenamiento: Capacitar a empleados en riesgos y buenas prácticas. 
- Inspirado en NIST CSF PR.AT-2 - Entrenamiento para personal privilegiado: Formar a administradores en seguridad avanzada. 
- Inspirado en CIS Control 14 - Educación en seguridad: Realizar simulacros (ejemplo: campañas de phishing). 
- Inspirado en SCF 701 - Medición de cultura: Evaluar actitudes y comportamientos mediante encuestas o métricas (ejemplo: % de empleados que reportan incidentes). 
- Inspirado en ISO 22301 7.3 - Comunicación: Fomentar una narrativa de seguridad compartida en la organización. 

Descripción: Estos controles transforman la cultura al empoderar a los individuos, alineándose con la idea de cambio de lo particular a lo general. 

## Cuantificación del Modelo Kolm3na

La medición matemática de los indicadores del modelo Kolm3na, incluyendo el Índice de Ciberresiliencia (R<sub>index</sub>), la variedad organizacional, las cuatro capacidades (conservación, robustez, adaptación y antifragilidad), y las fases, entregan un enfoque estructurado que integra los aportes teóricos del modelo y métricas derivadas de controles relacionados. 

El modelo Kolm3na es un marco multidimensional inspirado en la estructura de una colmena, diseñado para madurar la ciberresiliencia de las organizaciones a través de siete fases progresivas. Se basa en la Ley de Variedad Requerida de W. Ross Ashby, que establece que la variedad interna (V<sub>org</sub>) de una organización debe igualar o superar la variedad externa de amenazas (V<sub>entorno</sub>) para un control efectivo. El modelo integra tres dimensiones—personal, organizacional y estatal—y se alinea con estándares como ISO 27001, NIST CSF y CIS Controls. Las cuatro capacidades clave (conservación, robustez, adaptación y antifragilidad) se desarrollan a lo largo de las fases, aumentando V<sub>org</sub> desde aproximadamente 10<sup>3</sup> estados iniciales hasta ≥ 10<sup>7</sup> estados en la fase 7, mientras V<sub>entorno</sub> se estima en 10<sup>7</sup> estados. 

### Medición del Índice de Ciberresiliencia (Rindex)

El Rindex se trata de una evaluación basada en la variedad requerida, es decir, la relación entre V<sub>org</sub> y V<sub>entorno</sub>. Dado que V<sub>org</sub> aumenta a través de las fases y V<sub>entorno</sub> es constante, se propone una fórmula matemática que normaliza este crecimiento: 

<p class="formula" markdown>**R**<sub>index</sub> **= ( ( log**<sub>10</sub> **(V**<sub>org</sub>**) − 3) / 4) × 100**</p>

Explicación: Esta fórmula mapea el crecimiento de V<sub>org</sub> desde el estado inicial (V<sub>org</sub> = 10<sup>3</sup>, log<sub>10</sub>(10<sup>3</sup>) = 3) hasta el objetivo final (V<sub>entorno</sub> = 10<sup>7</sup>, log<sub>10</sub>(10<sup>7</sup>) = 7). El denominador (4) es la diferencia entre log<sub>10</sub>(10<sup>7</sup>) y log<sub>10</sub>(10<sup>3</sup>), lo que asegura que R<sub>index</sub> varíe de 0% a 100%.   

Ejemplo práctico: Si V<sub>org</sub> = 10<sup>5</sup> (log<sub>10</sub>(10<sup>5</sup>) = 5), entonces R<sub>index</sub> = ((5 - 3)/4) \* 100 = (2/4) \* 100 = 50%. Esto significa que la organización ha alcanzado el 50% de su capacidad de resiliencia en comparación con el objetivo.   

Esta métrica proporciona una visión general del progreso, fácil de entender como un porcentaje, sin necesidad de cálculos complejos. 

### Medición de la Variedad Organizacional (Vorg)

V<sub>org</sub> representa la variedad interna de respuestas de la organización a las amenazas cibernéticas. Dado que el modelo especifica valores objetivo para V<sub>org</sub> en cada fase (por ejemplo, 10<sup>4</sup> en la fase 1, 10<sup>7</sup> en la fase 7), se medira V<sub>org</sub> evaluando el progreso en las fases. Valores objetivo de V<sub>org</sub> por fase: 

- Fase 0 (inicial): 10<sup>3</sup>
- Fase 1: 10<sup>4</sup>
- Fase 2: 10<sup>5</sup>
- Fase 3: 5x10<sup>5</sup>
- Fase 4: 10<sup>6</sup>
- Fase 5: 5x10<sup>6</sup>
- Fase 6: 8x10<sup>6</sup>
- Fase 7: 10<sup>7</sup>

Cálculo de V<sub>org</sub>: Si la fase k está completamente completada y la fase k+1 está al p% completada (0 ≤ p ≤ 1), entonces: 

<p class="formula" markdown>**Vorg = Vorg**<sub>k</sub> **× ( (Vorg**<sub>k</sub> **+ 1) / Vorg**<sub>k</sub> **)**<sup>p</sup></p>

Esta fórmula interpola exponencialmente entre los valores objetivo, reflejando el crecimiento no lineal de V<sub>org</sub>. Por ejemplo, si la fase 2 está completada (V<sub>org</sub> = 10<sup>5</sup>) y la fase 3 está al 50% (p = 0.5), entonces V<sub>org</sub> = 10<sup>5</sup> \* (5x10<sup>5</sup> / 10<sup>5</sup>)<sup>0.5</sup> = 10<sup>5</sup> \* 5<sup>0.5</sup> ≈ 2.236 x 10<sup>5</sup>.   

Cómo determinar p: p se calcula como el promedio de la completitud de los controles o métricas definidos para la fase k+1. Por ejemplo, si la fase tiene 10 controles y 5 están implementados, p = 0.5.   

Este enfoque permite medir el progreso continuo, incluso si una fase no está completamente terminada, y es intuitivo al reflejar el aumento exponencial de capacidades. 

### Medición de las Cuatro Capacidades

Las cuatro capacidades (conservación, robustez, adaptación y antifragilidad) se desarrollan a lo largo de las fases y pueden medirse mediante KPIs específicos, derivados de controles relacionados y teorías interdisciplinarias. A continuación, se proponen métricas para cada una, normalizadas de 0 a 100 y promediadas para obtener una puntuación por capacidad: 

| Capacidad | Descripción | KPIs Propuestos |
|---|---|---|
| Conservación | Mantener funciones esenciales durante disrupciones. | - Disponibilidad de sistemas críticos durante ataques (% uptime).<br />- Tiempo de recuperación objetivo (RTO, en horas, comparado con meta).<br />- Éxito en pruebas de continuidad de negocio (%). |
| Robustez | Resistir perturbaciones sin colapsar. | - Porcentaje de vulnerabilidades parcheadas dentro de un plazo.<br />- Número de incidentes de seguridad prevenidos.<br />- Cumplimiento con estándares de seguridad (%). |
| Adaptación | Ajustar respuestas dinámicamente a cambios. | - Frecuencia de actualizaciones de políticas de seguridad (por año).<br />- Tiempo promedio para implementar nuevas tecnologías (en días).<br />- Número de sesiones de capacitación de seguridad por año. |
| Antifragilidad | Mejorar ante estrés y eventos impredecibles. | - Número de mejoras implementadas post-incidente.<br />- Reducción en la frecuencia o severidad de incidentes (%).<br />- Tasa de reportes de incidentes por empleados (%). |

Normalización: Cada KPI se escala de 0 a 100 usando el método min-max: (valor - mínimo) / (máximo - mínimo) × 100, ajustado según el contexto. Por ejemplo, para RTO, si el objetivo es 4 horas y el actual es 6, el KPI podría ser (4/6)\*100 = 66.67%.   

Estas métricas permiten evaluar cada capacidad de manera independiente, facilitando la identificación de áreas de mejora y alineándose con los objetivos de cada fase. 

### Medición por Fases

Cada fase del modelo Kolm3na tiene objetivos específicos y métricas asociadas, que se pueden medir para evaluar su progreso. A continuación, se detalla una lista ampliada de métricas por fase, considerando los aportes teóricos y controles relacionados, como se desprende del análisis de la fase 1 y la extrapolación a las demás: 

| Fase | Objetivo Principal | Métricas Propuestas (Ejemplos) |
|---|---|---|
| Fase 1: Entendimiento del Negocio | Identificar activos críticos y propósito organizacional. | - Porcentaje de activos críticos identificados (objetivo: 90%).<br />- Existencia de una política de seguridad aprobada (sí/no).<br />- Porcentaje de procesos críticos con análisis de impacto (BIA) completado (objetivo: 90%).<br />- Exactitud de la clasificación de activos (porcentaje correctamente clasificados).<br />- Puntuación de satisfacción de stakeholders en el entendimiento del contexto (encuesta).<br />- Porcentaje de entrevistados, stakeholders, con conocimientos en ciberseguridad (objetivo: 90%). |
| Fase 2: Análisis Dinámico del Riesgo | Cuantificar riesgos inherentes y residuales. | - Porcentaje de riesgos identificados y cuantificados.<br />- Cobertura de identificación de vulnerabilidades en activos críticos.<br />- Cobertura de identificación de amenazas en activos críticos.<br />- Exactitud de las evaluaciones de riesgo (correlación con incidentes reales).<br />- Frecuencia de actualizaciones de evaluaciones de riesgo.<br />- Cobertura de escenarios de riesgo en simulaciones (por ejemplo, Monte Carlo).<br />- Reducción en riesgos no identificados. |
| Fase 3: Definición del Ambiente de Control y Estructura de Gobierno | Diseñar marco de gobernanza y métricas. | - Existencia de un marco de gobernanza (sí/no).<br />- Número de KPIs definidos para seguridad.<br />- Alineación de KPIs con objetivos de negocio (puntuación).<br />- Frecuencia de reuniones de gobernanza.<br />- Nivel de participación de stakeholders en procesos de gobernanza. |
| Fase 4: Implementación de Controles Higiénicos | Mitigar riesgos comunes. | - Porcentaje de controles básicos implementados (por ejemplo, CIS Top 20).<br />- Reducción en vulnerabilidades comunes (%).<br />- Tiempo para parchear vulnerabilidades críticas.<br />- Tasa de finalización de capacitaciones de conciencia de usuarios.<br />- Tasa de detección de incidentes para amenazas básicas. |
| Fase 5: Implementación de Controles Basales-Medios | Gestionar riesgos moderados. | - Porcentaje de controles intermedios implementados.<br />- Reducción en riesgos moderados (%).<br />- Efectividad de medidas de control de acceso.<br />- Tasa de éxito en pruebas de penetración.<br />- Cumplimiento con requisitos regulatorios (%). |
| Fase 6: Controles Avanzados de Ciberresiliencia | Implementar controles para amenazas complejas. | - Porcentaje de controles avanzados implementados.<br />- Capacidad para detectar y responder a ataques sofisticados.<br />- Tiempo medio para detectar (MTTD) y responder (MTTR).<br />- Tasa de éxito en ejercicios de equipo rojo.<br />- Integración de inteligencia de amenazas. |
| Fase 7: Transformación de la Cultura de Ciberseguridad | Desarrollar cultura sostenible. | - Participación de empleados en iniciativas de seguridad (%).<br />- Tasa de reportes de incidentes por empleados (%).<br />- Puntuaciones en evaluaciones culturales de seguridad (encuesta).<br />- Número de campeones o defensores de seguridad.<br />- Métricas de mejora continua (por ejemplo, lecciones aprendidas implementadas). |

Cálculo de la puntuación por fase: Para cada métrica, se calcula (valor actual / valor objetivo) × 100, con un límite de 100%. Si la métrica es binaria (sí/no), se asigna 100% si es "sí" y 0% si es "no". La puntuación general de la fase puede ser el promedio de las métricas, asegurando coherencia con los propósitos del modelo, como la protección de activos críticos en la fase 1 o la prevención de incidentes en la fase 6. 

La medición asegura coherencia al vincular R<sub>index</sub> con el progreso de V<sub>org</sub>, midiendo las capacidades mediante KPIs específicos y evaluando cada fase con métricas alineadas a sus objetivos. Se han considerado los aportes teóricos revisados en éste libro como la teoría de sistemas, la complejidad y la antifragilidad de Nassim Nicholas Taleb, así como prácticas estándares de ciber resiliencia en específico del Foro Económico Mundial “The Cyber Resilience Index Advancing Organizational Cyber Resilience”. Estas mediciones permiten una evaluación cuantitativa que refleja el propósito del modelo de transformar organizaciones en sistemas adaptativos y resilientes frente a amenazas cibernéticas.
