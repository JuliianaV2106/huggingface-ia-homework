from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

modelo = "google/flan-t5-small"

tokenizer = AutoTokenizer.from_pretrained(modelo)
model = AutoModelForSeq2SeqLM.from_pretrained(modelo)

print(" Chatbot listo. Escribe 'salir' para terminar.\n")

while True:
    pregunta = input("Tú: ")
    if pregunta.lower() == "salir":
        print("Chatbot: ¡Bye baby!")
        break

    inputs = tokenizer(pregunta, return_tensors="pt")
    outputs = model.generate(**inputs, max_length=100)

    respuesta = tokenizer.decode(outputs[0], skip_special_tokens=True)
    print("Chatbot:", respuesta)
