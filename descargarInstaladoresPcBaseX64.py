import os
import requests

# Carpeta donde se guardarán los instaladores descargados y copiados
CARPETA_DESCARGAS = "instaladores"

# Diccionario con los programas y sus URLs oficiales de descarga
PROGRAMAS = {
    "WinRAR": "https://www.rarlab.com/rar/winrar-x64-623es.exe",
    "Avast": "https://www.avast.com/es-ar/download-thank-you.php?product=FAV-ONLINE&locale=es-ar&direct=1",
    "Ccleaner": "https://bits.avcdn.net/productfamily_CCLEANER7/insttype_FREE/platform_WIN/installertype_ONLINE/build_RELEASE/cookie_mmm_ccl_012_999_a9k_m",
    "Google Chrome": "https://dl.google.com/chrome/install/latest/chrome_installer.exe"
}


def crear_carpeta():
    """Crea la carpeta de descargas si no existe."""
    if not os.path.exists(CARPETA_DESCARGAS):
        os.makedirs(CARPETA_DESCARGAS)
        print(f"📁 Carpeta creada: {CARPETA_DESCARGAS}")


def descargar_programa(nombre, url):
    """Descarga un programa desde su URL."""
    archivo_destino = os.path.join(CARPETA_DESCARGAS, f"{nombre}.exe")

    if os.path.exists(archivo_destino):
        print(f"✅ {nombre} ya fue descargado.")
        return archivo_destino

    print(f"⬇️ Descargando {nombre}...")

    try:
        respuesta = requests.get(url, stream=True, timeout=30)
        respuesta.raise_for_status()

        total = int(respuesta.headers.get("content-length", 0))
        descargado = 0

        with open(archivo_destino, "wb") as f:
            for chunk in respuesta.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    descargado += len(chunk)
                    porcentaje = descargado * 100 / total if total else 0
                    print(f"\rProgreso {nombre}: {porcentaje:.1f}%", end="")

        print(f"\n✅ {nombre} descargado correctamente.\n")
        return archivo_destino

    except Exception as e:
        print(f"❌ Error al descargar {nombre}: {e}")
        return None


def ejecutar_instalador(ruta):
    """Ejecuta un instalador .exe (solo Windows)."""
    try:
        os.startfile(ruta)
        print(f"🚀 Ejecutando instalador: {ruta}")
    except Exception as e:
        print(f"❌ No se pudo ejecutar {ruta}: {e}")


def main():
    crear_carpeta()

    rutas_instaladores = []

    for nombre, url in PROGRAMAS.items():
        ruta = descargar_programa(nombre, url)
        if ruta:
            rutas_instaladores.append(ruta)

    if not rutas_instaladores:
        print("⚠️ No se descargó ningún programa.")
        return

    ejecutar = input("\n¿Deseas ejecutar los instaladores ahora? (s/n): ")
    if ejecutar.lower() == "s":
        for ruta in rutas_instaladores:
            ejecutar_instalador(ruta)


if __name__ == "__main__":
    main()
