# Hugging Face IA homework

Este repositorio contiene dos aplicaciones web desarrolladas en Python que utilizan modelos de inteligencia artificial disponibles en la plataforma Hugging Face. Cada aplicación emplea un modelo diferente, con el objetivo de demostrar la versatilidad de los modelos preentrenados y su aplicación en distintos contextos.

---

## 1. Chatbot Generativo de Texto

### Descripción
Esta aplicación implementa un chatbot capaz de responder preguntas en lenguaje natural. El sistema recibe una entrada de texto por parte del usuario y genera una respuesta de forma automática, simulando una conversación básica.

### Modelo utilizado
**google/flan-t5-small**

### Tipo de modelo
Modelo generativo de lenguaje (Text-to-Text)

### Funcionamiento del modelo
FLAN-T5 es un modelo basado en la arquitectura Transformer, entrenado para resolver múltiples tareas de procesamiento de lenguaje natural mediante instrucciones en texto. El modelo recibe una entrada textual y genera una salida también en formato de texto, lo que permite tareas como:
- Preguntas y respuestas
- Explicaciones de conceptos
- Generación de texto corto

En esta aplicación, el modelo se utiliza para generar respuestas claras y breves a partir de preguntas realizadas por el usuario.

### Características relevantes
- Modelo preentrenado
- Ejecutado de manera local
- No requiere conexión a internet una vez descargado
- Pertenece a la categoría de inteligencia artificial generativa

---

## 2. Detección de Emociones Faciales con Cámara

### Descripción
Esta aplicación web utiliza la cámara del dispositivo para capturar imágenes del rostro del usuario y analizar la emoción predominante presente en la imagen. El sistema procesa la imagen capturada y devuelve la emoción detectada junto con un nivel de confianza.

### Modelo utilizado
**dima806/facial_emotions_image_detection**

### Tipo de modelo
Modelo de clasificación de imágenes (Visión por Computador)

### Funcionamiento del modelo
El modelo está entrenado para reconocer patrones faciales asociados a diferentes emociones humanas. A partir de una imagen de entrada, el modelo clasifica la emoción predominante, tales como:
- Felicidad
- Tristeza
- Enojo
- Neutralidad
- Sorpresa

El procesamiento se realiza completamente en el backend, donde la imagen capturada por la cámara es enviada al modelo para su análisis.

### Características relevantes
- Modelo de visión por computador
- Clasificación supervisada
- Uso de imágenes como entrada
- Ejecución local mediante Flask
- Enfoque no generativo (modelo discriminativo)

---

## Tecnologías Utilizadas
- Python
- Flask
- Hugging Face Transformers
- Modelos preentrenados de Hugging Face
- HTML, CSS y JavaScript
- Acceso a cámara mediante Web APIs





