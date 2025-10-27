from flask import Flask, redirect, render_template, request, url_for, flash
import pymysql

app = Flask (__name__)
app.secret_key = "secretkey"

def connect_to_bd():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="bd_mibollito",
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route('/')
def index():
    try:
        conn = connect_to_bd()
        cur = conn.cursor()
        cur.execute("SELECT * FROM productos")
        data = cur.fetchall()
        cur.close()
        conn.close()
        return render_template('index.html', aprendices=data)
    except Exception as e:
        flash (f"Error al obtener datos: {e}")
        return render_template('index.html', aprendices=[], menssage=f"Error al obtener datos: {e}", message_type="error")
    
@app.route('/movimientos')
def movimientos():
    try:
        conn = connect_to_bd()
        cur = conn.cursor()
        cur.execute("SELECT * FROM movimientos_inventario")
        data = cur.fetchall()
        cur.close()
        conn.close()
        return render_template('movimiento.html', aprendices=data)
    except Exception as e:
        flash (f"Error al obtener datos: {e}")
        return render_template('movimiento.html', aprendices=[], menssage=f"Error al obtener datos: {e}", message_type="error")
    
# Ruta para agregar un nuevo aprendiz

@app.route('/producto', methods=['GET', 'POST'])
def producto():
    if request.method == 'POST':
        nombre = request.form['nombre']
        id_categoria = request.form['id_categoria']
        descripcion = request.form['descripcion']
        precio = request.form['precio']
        stock = request.form['stock']
        id_proveedor = request.form['id_proveedor']

        try:
            conn = connect_to_bd()
            cur = conn.cursor()
            sql = """
                INSERT INTO productos 
                (nombre, id_categoria, descripcion, precio, stock, id_proveedor)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            cur.execute(sql, (nombre, id_categoria, descripcion, precio, stock, id_proveedor))
            conn.commit()
            cur.close()
            conn.close()
            flash('✅ Producto agregado correctamente.')
            return redirect(url_for('producto'))
        except Exception as e:
            print(f"Error al agregar producto: {e}")
            flash(f"❌ Error al agregar producto: {e}")
            return redirect(url_for('producto'))
    else:
        try:
            conn = connect_to_bd()
            cur = conn.cursor()
            cur.execute("SELECT * FROM productos")
            productos = cur.fetchall()
            cur.close()
            conn.close()
            return render_template('producto.html', productos=productos)
        except Exception as e:
            flash(f"❌ Error al cargar productos: {e}")
            return render_template('producto.html')

    
if __name__ == '__main__':
    app.run(debug=True)