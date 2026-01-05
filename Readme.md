# Asistente de Descarga e Instalador

Este es otro pequeño script de productividad. En este caso resuelve uno de mis tiempos muertos como soporte técnico ya que requiero descargar e instalar las últimas versiones de un conjunto de cuatro (4) programas para
los equipos nuevos o para su actualización.

## Funcionamiento

El script cuenta con dos grandes partes, un diccionario (entrada de datos) donde guardo las rutas de descarga de los sitios oficiales (WinRAR, Avast, Google Chrome y  Ccleaner). Posteriormente se verifica la existencia de la carpeta "Instaldorse"; si no existe se crea.
Para el menejo de las descargas utilizo el modulo "requests" para veificar la respuesta del sitio de descarga.