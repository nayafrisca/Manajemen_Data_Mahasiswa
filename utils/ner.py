entities = [

    "Prabowo",
    "JICA",
    "ADB",
    "BOPPJ",
    "Pantura",
    "Semarang",
    "Demak",
    "Pekalongan"

]


def extract_entity(text):

    hasil = []

    for entity in entities:

        if entity.lower() in text.lower():

            hasil.append(entity)

    return hasil