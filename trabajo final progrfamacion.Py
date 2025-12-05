
import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

PRODUCTO_BUSCADO = "accesorios celular"


def obtener_datos_amazon():
    url = f"https://www.amazon.com.mx/s?k={PRODUCTO_BUSCADO.replace(' ', '+')}"
   
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
        "Accept-Language": "es-MX,es;q=0.9"
    }

    print("Intentando conectar con Amazon...")
    lista_final = []

    try:
        response = requests.get(url, headers=headers, timeout=5)

 
        if response.status_code != 200:
            raise Exception("Bloqueo de Amazon detectado.")

        soup = BeautifulSoup(response.content, "html.parser")
       
        resultados = soup.find_all("div", {"data-component-type": "s-search-result"})

        for item in resultados:
            try:
                
                titulo = item.find("h2").text.strip()
               
                precio_elem = item.find("span", class_="a-price-whole")

                if precio_elem and titulo:
                   
                    precio_txt = precio_elem.text.replace(",", "").replace(".", "")
                    precio_num = float(precio_txt)
                   
                    nombre_corto = titulo[:20] + "..."
                    lista_final.append({"nombre": nombre_corto, "precio": precio_num})
            except:
                
                continue

       
        if len(lista_final) < 5:
             raise Exception("No se pudieron extraer suficientes datos.")
        print("Datos extraídos de la web correctamente.")
        return lista_final

    except Exception as e:
        print(f"Nota: No se pudo extraer datos en tiempo real ({e}).")
        print("Usando datos de ejemplo para generar las gráficas.")
      
        return [
            {"nombre": "Funda Básica", "precio": 120.0},
            {"nombre": "Cable Tipo C", "precio": 85.0},
            {"nombre": "Protector Cristal", "precio": 99.0},
            {"nombre": "Soporte de Auto", "precio": 150.0},
            {"nombre": "Kit Limpieza", "precio": 50.0},
            {"nombre": "Audífonos BT", "precio": 299.0},
            {"nombre": "Soporte Anillo", "precio": 45.0},
            {"nombre": "Adaptador USB", "precio": 110.0},
            {"nombre": "Cargador Pared", "precio": 190.0},
            {"nombre": "Funda Uso Rudo", "precio": 250.0},
        ]


todos_los_productos = obtener_datos_amazon()


seleccionados = todos_los_productos[:10]


nombres_grafica = [p['nombre'] for p in seleccionados]
precios_grafica = [p['precio'] for p in seleccionados]


print("\nGenerando Gráfica de Barras...")
plt.figure(figsize=(10, 6)) 


barras = plt.bar(nombres_grafica, precios_grafica, color='#4a90e2')

plt.title('Comparativa de Precios de Productos Seleccionados', fontsize=14)
plt.ylabel('Precio (MXN)')

plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', linestyle='--', alpha=0.5)


for barra in barras:
    altura = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2., altura + 5,
             f'${int(altura)}',
             ha='center', va='bottom', fontsize=9)


plt.tight_layout() 
plt.show()



print("\nGenerando Cuadro de Ofertas...")


ofertas = [p for p in seleccionados if p['precio'] < 200]

if ofertas:
    
    plt.figure(figsize=(8, 4))

  
    texto_contenido = "LISTA DE OFERTAS (Menores a $200)\n" + "-"*35 + "\n\n"
    for item in ofertas:
        texto_contenido += f"• {item['nombre']} --> ${item['precio']}\n"

    plt.axis('off')

   
    plt.text(0.5, 0.5, texto_contenido,
             ha='center', va='center', fontsize=12,
             bbox=dict(boxstyle="round,pad=1", facecolor='white', edgecolor='#aaaaaa', linewidth=2))

    plt.title("Resumen Gráfico de Ofertas")
    plt.show()

else:
    print("\nNota: No se encontraron productos menores a 200 pesos en esta selección.")