import streamlit as st
import os # Not directly used for file operations in Streamlit, but kept from original script

# --- Polybius Cipher Definitions ---

# Define the Polybius matrix
# Definir la matriz de Polybius
matriz_polybius = [
    ['A', 'B', 'C', 'D', 'E'],
    ['F', 'G', 'H', 'I', 'K'],  # I and J are equivalent
    ['L', 'M', 'N', 'O', 'P'],
    ['Q', 'R', 'S', 'T', 'U'],
    ['V', 'W', 'X', 'Y', 'Z']
]

# Create encryption and decryption dictionaries
# Crear diccionario de cifrado y descifrado
cifrado_dict = {}
descifrado_dict = {}

for i in range(5):
    for j in range(5):
        letra = matriz_polybius[i][j]
        cifrado_dict[letra] = f"{i+1}{j+1}"  # Coordinates as key
        descifrado_dict[f"{i+1}{j+1}"] = letra

# Consider 'I' and 'J' as equal
# Considerar 'I' y 'J' como iguales
cifrado_dict['J'] = cifrado_dict['I']

# --- Polybius Cipher Functions ---

def cifrado_polybius(mensaje):
    """
    Cifra un mensaje usando la cuadrícula de Polybius.
    Encrypts a message using the Polybius square.
    """
    mensaje = mensaje.upper().replace("J", "I")  # Convert to uppercase and treat 'J' as 'I'
    
    # Initialize an empty list to store encrypted parts
    encrypted_parts = []
    
    # Iterate through each character in the message
    for letra in mensaje:
        if letra.isalpha():
            # If it's an alphabet character, get its Polybius code
            encrypted_parts.append(cifrado_dict.get(letra, '')) # Use .get to handle characters not in dict gracefully
        elif letra.isspace():
            # If it's a space, add a space to maintain word separation
            encrypted_parts.append(" ")
        # Other characters are ignored as per original script's logic for "join"
    
    # Join the encrypted parts with spaces
    texto_cifrado = "".join(encrypted_parts)
    return texto_cifrado.strip() # Remove leading/trailing spaces

def descifrado_polybius(mensaje_cifrado):
    """
    Descifra un mensaje cifrado con la cuadrícula de Polybius.
    Decrypts a message encrypted with the Polybius square.
    """
    # Remove spaces from the input string to process pairs of digits
    numeros_concatenados = mensaje_cifrado.replace(" ", "")
    
    # Ensure the string length is even for proper pairing
    if len(numeros_concatenados) % 2 != 0:
        return "Error: El texto cifrado no tiene una longitud par de dígitos."

    texto_descifrado = ""
    # Iterate through the concatenated numbers, taking two digits at a time
    for i in range(0, len(numeros_concatenados), 2):
        par = numeros_concatenados[i:i+2]
        # Look up the pair in the decryption dictionary
        decrypted_char = descifrado_dict.get(par, '') # Use .get to handle invalid pairs gracefully
        texto_descifrado += decrypted_char
        
    return texto_descifrado

# --- Streamlit User Interface ---

st.set_page_config(page_title="Cifrador de Polybius", layout="centered")

st.title("🔐 Cifrador de Polybius")
st.subheader("(I y J son equivalentes)")
st.markdown("---")
st.write("Script desarrollado por **Marcos Sebastian Cunioli** - Especialista en Ciberseguridad")
st.markdown("---")

# Display Polybius Matrix
st.subheader("Matriz de Polybius:")
matrix_display = ""
for row in matriz_polybius:
    matrix_display += "| " + " | ".join(row) + " |\n"
st.code(matrix_display)
st.markdown("---")

# Encryption Section
st.header("Cifrar Mensaje")
mensaje_original = st.text_area("Ingrese el mensaje a cifrar:", height=100, key="cifrar_mensaje")

if st.button("Cifrar Mensaje", key="btn_cifrar"):
    if mensaje_original:
        cifrado = cifrado_polybius(mensaje_original)
        st.success(f"**Texto cifrado:** `{cifrado}`")

        st.download_button(
            label="Descargar Texto Cifrado",
            data=cifrado,
            file_name="mensaje_cifrado_polybius.txt",
            mime="text/plain"
        )
    else:
        st.warning("Por favor, ingrese un mensaje para cifrar.")

st.markdown("---")

# Decryption Section
st.header("Descifrar Mensaje")

opcion_descifrado = st.radio(
    "¿Cómo desea descifrar el mensaje?",
    ("Ingresar texto cifrado directamente", "Cargar desde un archivo"),
    key="opcion_descifrado"
)

if opcion_descifrado == "Ingresar texto cifrado directamente":
    mensaje_cifrado_input = st.text_area("Ingrese el texto cifrado (solo números, ej. 11 12 13):", height=100, key="descifrar_input")
    if st.button("Descifrar Texto", key="btn_descifrar_input"):
        if mensaje_cifrado_input:
            descifrado = descifrado_polybius(mensaje_cifrado_input)
            if "Error" in descifrado:
                st.error(descifrado)
            else:
                st.info(f"**Texto descifrado:** `{descifrado}`")
        else:
            st.warning("Por favor, ingrese el texto cifrado para descifrar.")

elif opcion_descifrado == "Cargar desde un archivo":
    archivo_cargado = st.file_uploader("Cargue un archivo de texto (.txt) con el mensaje cifrado:", type="txt", key="file_uploader")
    if st.button("Descifrar Archivo", key="btn_descifrar_file"):
        if archivo_cargado is not None:
            contenido_archivo = archivo_cargado.read().decode("utf-8").strip()
            if contenido_archivo:
                descifrado = descifrado_polybius(contenido_archivo)
                if "Error" in descifrado:
                    st.error(descifrado)
                else:
                    st.info(f"**Texto descifrado desde archivo:** `{descifrado}`")
            else:
                st.error("El archivo cargado está vacío o no se pudo leer.")
        else:
            st.warning("Por favor, cargue un archivo para descifrar.")

st.markdown("---")
st.markdown("Una herramienta de criptografía clásica para fines educativos y demostrativos.")
