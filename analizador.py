
# Nombre del archivo que contiene los datos de los estudiantes
ARCHIVO_DATOS = "estudiantes.txt"
NOTA_MINIMA_APROBACION = 70

print("--- Sistema de Análisis de Notas ---")
print(f"Analizando datos desde: {ARCHIVO_DATOS}")
print(f"Nota mínima para aprobar: {NOTA_MINIMA_APROBACION}\n")

try:
    with open(ARCHIVO_DATOS, 'r') as archivo:
        # Bucle principal para leer el archivo línea por línea
        for linea in archivo:
            # Limpiamos la línea de espacios y saltos de línea y la dividimos por comas.
            # Ejemplo: "Juan Perez,85,90,78\n" -> ["Juan Perez", "85", "90", "78"]
            partes = linea.strip().split(',')
            
            # El nombre es la primera parte.
            nombre = partes[0]
            
            # Las notas son el resto de las partes (desde el índice 1).
            # Usaremos una lista temporal para guardar solo los valores numéricos.
            notas = []
            
            # -----------------------------------------------------------------
            # LÓGICA DE REPASO: Recorre las partes restantes y convierte a número.
            # -----------------------------------------------------------------
            
            # Tu bucle FOR aquí: itera sobre partes[1:]
            for nota_str in partes[1:]:
                # Convierte la nota de cadena de texto (string) a entero (int)
                notas.append(int(nota_str)) 

            # -----------------------------------------------------------------
            # CÁLCULO FINAL Y CONDICIONALES (Repaso)
            # -----------------------------------------------------------------
            
            # 1. Calcula la suma y el promedio (usando las funciones de Python para simplificar)
            suma = sum(notas)
            cantidad = len(notas)
            promedio = suma / cantidad

            # 2. Lógica IF/ELSE: Verifica si aprobó
            if promedio >= NOTA_MINIMA_APROBACION:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"

            # Imprime el reporte final para el estudiante
            print(f"Estudiante: {nombre:<15} | Promedio: {promedio:.2f} | Estado: {estado}")

except FileNotFoundError:
    print(f"\n¡ERROR CRÍTICO! No se encontró el archivo: {ARCHIVO_DATOS}")
    print("Asegúrate de que el archivo exista en la ubicación correcta.")
