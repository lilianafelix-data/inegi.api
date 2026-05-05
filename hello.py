from flask import Flask, jsonify, request
from supabase import create_client

app = Flask(__name__)


url = "https://uubsrzydngupjecybpyq.supabase.co"
key = "sb_publishable_VBhUUmdkQ3ou11QcOs-fqQ_hTlev-Or"

supabase = create_client(url, key)

# Ruta principal
@app.route("/")
def home():
    return "API INEGI funcionando"

# 1. Catalogo general
# GET /api/unidades
# ----------------------------
@app.route("/api/unidades")
def unidades():
    response = supabase.table("Establecimiento")\
        .select("*")\
        .limit(50)\
        .execute()

    return jsonify(response.data)


# ----------------------------
# 2. Consulta por ID
# GET /api/unidades/1
# ----------------------------
@app.route("/api/unidades/<int:id>")
def unidad_por_id(id):
    response = supabase.table("Establecimiento")\
        .select("*")\
        .eq("id_establecimiento", id)\
        .execute()

    return jsonify(response.data)


# ----------------------------
# 3. Buscar por nombre
# GET /api/unidades/buscar?nombre=tienda
# ----------------------------
@app.route("/api/unidades/buscar")
def buscar_nombre():
    nombre = request.args.get("nombre")

    response = supabase.table("Establecimiento")\
        .select("*")\
        .ilike("nom_estab", f"%{nombre}%")\
        .execute()

    return jsonify(response.data)


# ----------------------------
# 4. KPI por estado
# GET /api/estadisticas/total_por_estado
# ----------------------------
@app.route("/api/estadisticas/total_por_estado")
def total_por_estado():
    response = supabase.table("Estado")\
        .select("*")\
        .execute()

    return jsonify(response.data)


# ----------------------------
# 5. Filtros dinámicos
# GET /api/unidades/filtro?estado=1&actividad=2
# ----------------------------
@app.route("/api/unidades/filtro")
def filtro():
    actividad = request.args.get("actividad")
    localidad = request.args.get("localidad")

    query = supabase.table("Establecimiento").select("*")

    if actividad:
        query = query.eq("codigo_act", actividad)

    if localidad:
        query = query.eq("id_localidad", localidad)

    response = query.execute()

    return jsonify(response.data)


# ----------------------------
# 6. Perfil completo (JOIN manual)
# GET /api/unidades/1/perfil_completo
# ----------------------------
@app.route("/api/unidades/<int:id>/perfil_completo")
def perfil_completo(id):

    establecimiento = supabase.table("Establecimiento")\
        .select("*")\
        .eq("id_establecimiento", id)\
        .execute()

    contacto = supabase.table("Contacto")\
        .select("*")\
        .eq("identificacion", id)\
        .execute()

    return jsonify({
        "establecimiento": establecimiento.data,
        "contacto": contacto.data
    })


# ----------------------------
# 7. Geoespacial (simple)
# GET /api/unidades/cercanas
# ----------------------------
@app.route("/api/unidades/cercanas")
def cercanas():
    response = supabase.table("Establecimiento")\
        .select("*")\
        .limit(20)\
        .execute()

    return jsonify(response.data)


# ----------------------------
# Ejecutar servidor
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)