from  flask  import  Flask, render_template
import os
#inicializar la aplicacion en flask
app = Flask(__name__)
#rutas
@app.route("/")


#ejecutar mi servidor
if __name__ == '__main__':
    app.run(debug=True)