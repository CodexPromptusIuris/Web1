import streamlit as st
import pandas as pd
from PIL import Image
import os

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(
    page_title="Manualidades Botonería Temuco",
    page_icon="🧶",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- ESTILOS CSS (PERSONALIZADO ROSADO/FUCSIA DEL LOGO) ---
st.markdown("""
    <style>
    /* Color principal basado en tu logo (#E91E63 aprox) */
    .stApp a { color: #E91E63; }
    
    /* Estilo para centrar el logo */
    .logo-container {
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 20px 0;
    }
    
    /* Tarjetas de producto */
    .product-card { 
        background-color: white;
        border: 1px solid #f0f0f0; 
        padding: 20px; 
        border-radius: 15px; 
        text-align: center; 
        margin-bottom: 25px; 
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
        transition: all 0.3s ease;
    }
    .product-card:hover {
        transform: translateY(-5px);
        border: 1px solid #E91E63;
        box-shadow: 0 10px 20px rgba(233, 30, 99, 0.2);
    }
    
    .price-tag { 
        color: #2E7D32; /* Verde para precio */
        font-size: 1.4em; 
        font-weight: 800; 
        margin-top: 15px;
    }
    
    .category-header {
        color: #E91E63;
        text-transform: uppercase;
        letter-spacing: 1px;
        border-bottom: 3px solid #E91E63;
        padding-bottom: 10px;
        margin: 30px 0 20px 0;
    }
    
    /* Botones personalizados */
    .stButton>button {
        background-color: #E91E63;
        color: white;
        font-weight: bold;
        border-radius: 25px;
        border: none;
        padding: 10px 20px;
        width: 100%;
        transition: background-color 0.2s;
    }
    .stButton>button:hover {
        background-color: #C2185B; /* Un tono más oscuro al pasar el mouse */
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# --- GESTIÓN DEL CARRITO (SESSION STATE) ---
if 'carro' not in st.session_state:
    st.session_state.carro = []

def agregar_al_carro(item, precio):
    st.session_state.carro.append({"Producto": item, "Precio": precio})
    st.toast(f"✅ {item} agregado!", icon="🛍️")

def calcular_total():
    return sum(item['Precio'] for item in st.session_state.carro)

# --- DATOS DE PRODUCTOS (Basados en tus imágenes) ---
CATALOGO = {
    "🧶 Tejido y Lanas": [
        {"nombre": "Lana Reginella (Ovillo)", "precio": 2800, "desc": "Clásica. Carta de colores completa (Rojo, Fucsia, Gris...)", "img": "🧶"},
        {"nombre": "Cisne TodoDía Colors", "precio": 3500, "desc": "Hilado matizado multicolor, suave y antipilling.", "img": "🌈"},
        {"nombre": "Set Palillos / Crochet", "precio": 4500, "desc": "Herramientas esenciales para tus proyectos.", "img": "🥢"},
    ],
    "🎓 Bandas de Graduación": [
        {"nombre": "Banda 'Príncipe' Azul", "precio": 5000, "desc": "Satín azul rey con letras glitter dorado.", "img": "🤴"},
        {"nombre": "Banda 'Princesa' Rosa", "precio": 5000, "desc": "Satín rosa o blanco con letras elegantes.", "img": "👸"},
        {"nombre": "Banda Personalizada + Año", "precio": 7000, "desc": "Ej: 'Miss Arlette 2025'. Nombre y año a elección.", "img": "🎖️"},
        {"nombre": "Banda 'Miss' Certamen", "precio": 5000, "desc": "Para reinas de alianzas y concursos.", "img": "👑"},
    ],
    "👼 Recuerdos y Ceremonias": [
        {"nombre": "Frasquito Bautizo (Docena)", "precio": 12000, "desc": "Vidrio con mostacillas (azul/rosa) y tarjetita.", "img": "🍼"},
        {"nombre": "Librito Primera Comunión", "precio": 1500, "desc": "Con oraciones y sacramentos. Portada dorada.", "img": "📖"},
        {"nombre": "Angelito de Porcelana", "precio": 2200, "desc": "Figura delicada para recuerdos o decoración.", "img": "👼"},
        {"nombre": "Ramo Flores Rococó", "precio": 2500, "desc": "Ramillete de flores artificiales pequeñas.", "img": "💐"},
    ],
    "👰 Novias y Accesorios": [
        {"nombre": "Tocado Cristal Plata", "precio": 15900, "desc": "Peineta elegante con pedrería y perlas.", "img": "💎"},
        {"nombre": "Tiara Corona Strass", "precio": 18900, "desc": "Estilo princesa, máximo brillo para eventos.", "img": "🏰"},
        {"nombre": "Guantes Blancos", "precio": 4500, "desc": "Tela suave (lycra/satín), talla estándar.", "img": "🧤"},
        {"nombre": "Liga de Novia", "precio": 3900, "desc": "Encaje blanco tradicional con detalle floral.", "img": "💃"},
    ],
    "🪡 Costura y Botonería": [
        {"nombre": "Mix de Botones Coloridos", "precio": 2000, "desc": "Surtido de tamaños y colores vibrantes.", "img": "🔘"},
        {"nombre": "Set de Hilos Básicos", "precio": 3500, "desc": "Colores esenciales para costura.", "img": "🧵"},
        {"nombre": "Cintas de Satín (Metro)", "precio": 500, "desc": "Variedad de anchos y colores para decorar.", "img": "🎀"},
    ]
}

# --- BARRA LATERAL ---
with st.sidebar:
    st.header("📌 Menú Principal")
    opcion = st.radio("Navegar a:", ["Inicio", "Ver Catálogo", "Mi Carrito"], label_visibility="collapsed")
    
    st.divider()
    
    # Resumen del carrito
    st.subheader("🛍️ Estado del Carrito")
    num_items = len(st.session_state.carro)
    if num_items > 0:
        st.metric("Productos", num_items)
        st.metric("Total", f"${calcular_total():,}")
        if st.button("Ir a Pagar ➡️"):
            opcion = "Mi Carrito"
            st.rerun()
    else:
        st.info("Tu carrito está vacío.")

    st.divider()
    st.write("📍 **Ubicación:** Temuco, Chile")
    st.write("📸 **Instagram:** [@botoneriatemuco](https://www.instagram.com/botoneriatemuco)")

# --- PÁGINA: INICIO ---
if opcion == "Inicio":
    # --- LOGO CENTRAL ---
    # El código busca el archivo 'logo.png'. Si lo guardaste correctamente, aparecerá aquí.
    if os.path.exists("logo.png"):
        col_izq, col_centro, col_der = st.columns([1, 2, 1])
        with col_centro:
            st.image("logo.png", use_container_width=True)
    else:
        # Mensaje de respaldo si no encuentra la imagen
        st.markdown("<h1 style='text-align: center; color: #E91E63;'>MANUALIDADES BOTONERÍA TEMUCO</h1>", unsafe_allow_html=True)
        st.warning("⚠️ No se encontró 'logo.png'. Asegúrate de subir la imagen del logo con ese nombre exacto.")

    st.markdown("<h3 style='text-align: center; color: #666; margin-top: 20px;'>Inspirando creatividad con lanas, hilos y detalles únicos en Temuco.</h3>", unsafe_allow_html=True)
    
    st.divider()
    
    # Banner de accesos rápidos
    c1, c2, c3, c4 = st.columns(4)
    c1.info("🧶 **Tejido**\nLanas Reginella y Cisne")
    c2.error("🎓 **Graduación**\nBandas Personalizadas")
    c3.success("👼 **Recuerdos**\nBautizo y Comunión")
    c4.warning("👰 **Novias**\nTocados y Accesorios")

# --- PÁGINA: CATÁLOGO ---
elif opcion == "Ver Catálogo":
    st.title("🛒 Nuestro Catálogo")
    st.write("Explora nuestras categorías y añade tus favoritos al carrito.")
    
    # Pestañas por categoría
    categorias = list(CATALOGO.keys())
    tabs = st.tabs(categorias)
    
    for i, categoria in enumerate(categorias):
        with tabs[i]:
            st.markdown(f"<h3 class='category-header'>{categoria}</h3>", unsafe_allow_html=True)
            
            # Grid de productos (3 columnas)
            cols = st.columns(3)
            productos = CATALOGO[categoria]
            
            for idx, prod in enumerate(productos):
                with cols[idx % 3]:
                    st.markdown(f"""
                    <div class="product-card">
                        <div style="font-size: 60px; margin-bottom: 15px;">{prod['img']}</div>
                        <div style="font-weight: 800; font-size: 1.2em; margin-bottom: 10px;">{prod['nombre']}</div>
                        <div style="color: #777; font-size: 0.95em; min-height: 50px;">{prod['desc']}</div>
                        <div class="price-tag">${prod['precio']:,}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Clave única para el botón
                    btn_key = f"add_{categoria}_{idx}"
                    if st.button("Añadir al Carrito ➕", key=btn_key):
                        agregar_al_carro(prod['nombre'], prod['precio'])

# --- PÁGINA: CARRITO ---
elif opcion == "Mi Carrito":
    st.title("🛍️ Finalizar tu Pedido")
    
    if len(st.session_state.carro) == 0:
        st.info("Tu carrito está vacío. ¡Vuelve al catálogo para vitrinear!")
        if st.button("⬅️ Volver al Catálogo"):
            st.rerun()
    else:
        # Tabla de resumen
        df_carro = pd.DataFrame(st.session_state.carro)
        st.table(df_carro)
        
        total = calcular_total()
        st.markdown(f"<h2 style='text-align: right; color: #E91E63; border-top: 2px solid #eee; padding-top: 10px;'>Total a Pagar: ${total:,}</h2>", unsafe_allow_html=True)
        
        st.divider()
        st.subheader("📲 Enviar pedido por WhatsApp")
        st.write("Ingresa tus datos para generar el enlace de pedido automático.")
        
        col_form1, col_form2 = st.columns(2)
        nombre = col_form1.text_input("Tu Nombre (Obligatorio)")
        telefono = col_form2.text_input("Tu Teléfono (Opcional)")
        
        # --- CONFIGURACIÓN DE WHATSAPP ---
        NUMERO_TIENDA = "56912345678" # <--- ¡IMPORTANTE: CAMBIA ESTO POR TU NÚMERO REAL!
        
        mensaje_wa = f"Hola Botonería Temuco! Soy {nombre}. Confirmo mi pedido:%0A"
        for item in st.session_state.carro:
            mensaje_wa += f"• {item['Producto']} (${item['Precio']})%0A"
        mensaje_wa += f"%0A*TOTAL FINAL: ${total:,}*"
        
        url_wa = f"https://wa.me/{NUMERO_TIENDA}?text={mensaje_wa}"
        
        col_btn_izq, col_btn_der = st.columns([1, 2])
        
        with col_btn_izq:
            if st.button("🗑️ Vaciar Carrito", type="secondary"):
                st.session_state.carro = []
                st.rerun()
        
        with col_btn_der:
            if nombre:
                st.link_button("✅ Enviar Pedido por WhatsApp", url_wa, type="primary", use_container_width=True)
            else:
                st.warning("⚠️ Por favor, escribe tu nombre para poder enviar el pedido.")
