from flask import Flask, request, redirect, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

#Configuração do SQLITE
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///alunos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATONS'] = False

#Criar a instância AQLAlchemy
db = SQLAlchemy(app)

#Models - Definindo um modelo (tabela)
class Aluno(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), unique=True)
    idade = db.Column(db.Integer)

    def _repr_(self):
        return f'<Aluno{self.nome}>' #objeto

#Criar banco de dados
with app.app_context():
    db.create_all()

#rotas
@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome = request.form.get('nome')
    email = request.form.get('email')
    idade = request.form.get('idade')

    novo_aluno = Aluno(nome=nome, email=email, idade=idade)
    db.session.add(novo_aluno)
    db.session.commit()

    return redirect('/')


@app.route('/')
def listar():
    alunos = Aluno.query.all()

    return render_template('lista.html', alunos=alunos)


if __name__ == '__main__':
    app.run(debug=True)