from flask import Flask, render_template, request, flash, redirect, url_for, abort
app = Flask(__name__)
#secret key necessária para usar flash mensagens

app.config['SECRET_KEY'] = 'uma-chave-estrangeira-muito-segura'

@app.route("/formulário", methods = ['GET' , 'POST'])
def formulário():
    if request.method == 'POST' :
        nome = request.form.get('nome')

        email = request.form.get('email')

        print(f"Dados recebidos do formulário: Nome = {nome}, Email = {email}")

        flash = ("obrigado por se cadastrar , {nome}! " , "sucess")

        return redirect(url_for('formulário'))

    return render_template('formulário.html')

@app.route('/area-restrita')
def area_restrita():
    print("tentativa de acesso a área restrita sem autenticação.")
    abort(401)

def pagina_nao_encontrada(error):
    return render_template('404.html') , 404

@app.errorhandler(401)
def nao_autorizado(error):
    return render_template('401.html') , 401

@app.errorhandler(403)
def acesso_proibido(error):
    return render_template('403.html') , 403

if __name__ == '__main__':
    app.run(debug=True)

