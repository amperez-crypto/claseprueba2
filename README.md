# claseprueba2

## Descripción
Este proyecto es un **ejercicio de la clase de Infraestructura** de la **Especialización en Big Data**.

Es un trabajo práctico de aprendizaje enfocado en el desarrollo y comprensión de conceptos clave relacionados con la infraestructura de datos en el contexto de Big Data.

## Especialización
- **Programa**: Especialización DRN Big Data
- **Materia**: Infraestructura
- **Tipo**: Ejercicio práctico de clase

---

## 📚 Infraestructura para Grandes Bases de Datos: Guía Completa

### ¿Qué es la Infraestructura de Datos?

La infraestructura de datos es el **conjunto de herramientas, sistemas y recursos** que utilizamos para almacenar, organizar y acceder a información. Es como si fuera los "cimientos" de un edificio: aunque no los ves a diario, son fundamentales para que todo funcione correctamente.

Cuando hablamos de **grandes bases de datos (Big Data)**, nos referimos a cantidades enormes de información que no se pueden manejar con herramientas tradicionales.

### 🔑 Conceptos Clave Explicados

#### 1. **Base de Datos (Database)**
**Definición simple**: Un almacén digital organizado donde se guarda información.

- **Ejemplo cotidiano**: Es como un archivo gigante organizado en carpetas y subcarpetas
- **Por qué importa**: Sin una base de datos bien organizada, buscar información sería como buscar una aguja en un pajar

#### 2. **Escalabilidad**
**Definición**: La capacidad de un sistema para crecer sin perder rendimiento.

- **Pequeña escala**: Tu computadora personal con un documento
- **Gran escala**: Una empresa que recibe millones de transacciones por día
- **Desafío**: A medida que crece la información, el sistema debe ser capaz de seguir funcionando rápido

#### 3. **Replicación de Datos**
**Definición**: Hacer copias de la información en diferentes lugares.

- **Por qué es importante**: Si una computadora falla, tienes otras copias disponibles
- **Analogía**: Es como tener copias de seguridad de tus fotos importantes en diferentes teléfonos y nubes

#### 4. **Distribución de Datos (Particionamiento)**
**Definición**: Dividir la información entre múltiples computadoras en lugar de guardarla toda en una sola.

- **Ventaja**: Procesar información más rápido porque varios servidores trabajan simultáneamente
- **Ejemplo**: En lugar de una computadora buscando entre 1 millón de registros, 4 computadoras buscan en 250,000 registros cada una

#### 5. **Redundancia**
**Definición**: Tener información duplicada para evitar la pérdida de datos.

- **Es esencial para**: Garantizar que si algo falla, no pierdes datos importantes
- **Costo**: Usar más espacio de almacenamiento, pero mucho más seguro

#### 6. **Consistencia**
**Definición**: Asegurar que la información sea exacta y coherente en todas partes.

- **Problema**: Si cambias un dato en una parte del sistema, todos deben ver el cambio
- **Desafío**: Con datos distribuidos en muchas computadoras, mantener esto es complicado

#### 7. **Disponibilidad**
**Definición**: Que la información esté accesible cuando la necesites (24/7, idealmente).

- **Objetivo**: Los sistemas deben estar "arriba" (funcionando) la mayor parte del tiempo
- **Realidad**: Nada es 100% disponible, pero trabajamos para estar lo más cerca posible

#### 8. **Latencia**
**Definición**: El tiempo que tarda en llegar la información desde que la solicitas hasta que la recibes.

- **Baja latencia**: Respuesta rápida (ideal)
- **Alta latencia**: Lentitud (problema)
- **Analogía**: El tiempo entre presionar un botón y obtener un resultado

---

### 🏗️ Componentes de la Infraestructura

#### **Almacenamiento (Storage)**
- **¿Dónde vive la información?** En discos duros, unidades de estado sólido (SSD) o la nube
- **Tipos**:
  - **Almacenamiento en bloque**: Como un disco duro tradicional
  - **Almacenamiento de objetos**: Para guardar archivos grandes (fotos, videos, etc.)
  - **Almacenamiento estructurado**: Para bases de datos organizadas en tablas

#### **Procesamiento (Computation)**
- **¿Cómo procesamos los datos?** Con servidores que ejecutan consultas y análisis
- **Tipos**:
  - **Procesamiento en tiempo real**: Análisis inmediato (como un chatbot respondiendo)
  - **Procesamiento por lotes**: Analizar muchos datos durante la noche

#### **Red (Networking)**
- **¿Cómo se comunican?** A través de conexiones entre servidores
- **Importante porque**: La velocidad de la red afecta cuánto tarda en transferir información grandes

#### **Seguridad**
- **¿Cómo protegemos los datos?** Con encriptación, contraseñas y sistemas de control
- **Riesgos**: Hackers, pérdida de datos, acceso no autorizado

---

### 💡 Desafíos Principales del Big Data

| Desafío | Descripción | Solución |
|---------|-------------|----------|
| **Volumen** | Demasiada información para una computadora | Distribuir entre muchos servidores |
| **Velocidad** | Información llega muy rápido | Procesamiento en tiempo real |
| **Variedad** | Datos en diferentes formatos | Sistemas flexibles que adapten formatos |
| **Veracidad** | Algunos datos pueden ser inexactos | Validación y limpieza de datos |

---

### 🎯 Principios Fundamentales (El CAP Theorem)

Cuando diseñamos infraestructuras para Big Data, debemos elegir entre tres características:

1. **Consistencia (C)**: Los datos siempre son correctos
2. **Disponibilidad (A)**: El sistema siempre funciona
3. **Tolerancia a Particiones (P)**: El sistema funciona aunque haya fallos de comunicación

**La realidad**: No puedes tener los tres al 100%. Debes elegir cuál es más importante para tu caso.

---

### 📊 Ejemplo Práctico: Un Sistema de Red Social

Imagina que Facebook debe almacenar fotos de millones de usuarios:

1. **Almacenamiento**: Las fotos se guardan en cientos de servidores alrededor del mundo
2. **Replicación**: Cada foto está guardada 3 veces en diferentes lugares
3. **Distribución**: Cuando buscas fotos, el sistema pregunta al servidor más cercano a ti
4. **Consistencia**: Cuando subes una foto, todos ven el cambio en segundos
5. **Disponibilidad**: El sistema funciona 24/7 para millones de usuarios simultáneamente

---

### 🚀 Próximos Pasos para Aprender

1. Entiende cómo funciona una base de datos simple
2. Aprende sobre SQL y consultas
3. Explora tecnologías de Big Data (Hadoop, Spark, etc.)
4. Comprende cómo escalar sistemas
5. Domina temas de seguridad y gobernanza de datos

---

**Nota**: la infraestructura de datos es un campo en constante evolución. Los principios básicos permanecen, pero las tecnologías siempre están mejorando.
