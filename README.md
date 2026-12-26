# Poupe.me 🐷

Aplicação web para guardar quantias progressivas até atingir a meta que o próprio usuário definir, com liberdade para escolher quais valores marcar e cálculo automático do saldo e da sobra de cada depósito.

![Tela de definir o objetivo](screenshot-objetivo.png)
![Tela da cartela, com quadrados para marcar e marcados](screenshot-cartela.png)
![Tela de conclusão](screenshot-conclusao.png)

## Como funciona
O usuário informa quanto quer juntar (ex.: R$ 10.000) e o Poupe.me gera uma cartela de quadradinhos com valores progressivos (1, 2, 3, ...) até alcançar a meta — para R$ 10.000, a cartela vai de 1 a 141, totalizando R$ 10.011. Cada depósito entra como saldo (a "sobra"), e o usuário marca manualmente os quadradinhos que quiser: o valor é descontado do saldo e o quadradinho muda para o grupo dos marcados. Desmarcar devolve o valor à sobra. Ao completar a cartela, o programa comemora o total poupado e oferece começar de novo ou partir para uma meta maior.

## Funcionalidades
- Definir a meta de economia (ex.: R$ 10.000 ou R$ 50.000), com a cartela gerada automaticamente até o valor necessário
- Registrar depósitos de qualquer valor, que entram como crédito/saldo (sobra)
- Marcar manualmente os quadradinhos, que mudam para o grupo dos marcados
- Desmarcar um quadradinho, com o valor voltando para a sobra
- Acompanhar o progresso em valor e percentual, com barra visual
- Tela de conclusão com o total poupado e as opções "Faça de novo" e "Faça mais"
- Reiniciar o processo para começar uma nova meta

## Tecnologias
- Python 3
- Flask
- HTML5 e CSS3 (estilo em arquivo separado, com variáveis de cor)
- Sessão do Flask para guardar meta, saldo e marcações

## Como rodar
1. Clone o repositório: `git clone https://github.com/ZerderGun/poupe-me.git`
2. Entre na pasta: `cd poupe-me`
3. Crie e ative o ambiente virtual: `python -m venv venv` e `venv\Scripts\activate` (Windows)
4. Instale as dependências: `python -m pip install flask`
5. Rode o servidor: `python app.py`
6. Abra `http://localhost:5000` no navegador

## Próximos passos
- Cadastro e login de usuários, com o progresso de cada um salvo em banco de dados (SQLite)

## O que eu aprendi
O Poupe.me ajudou a consolidar meus conhecimentos em HTML e CSS. Foi muito bom ter iniciado esse projeto, porque fortaleceu a base de tecnologias que, por mais simples que sejam, fazem parte do principal: a visualização que o usuário vai ter da aplicação.

Minha maior dificuldade foi lidar com várias rotas diferentes: por mais que a lógica funcionasse, às vezes não funcionava perfeitamente da forma como eu queria. Outra dificuldade foi a estilização, já que eu ainda não tinha visto nada parecido com a ideia do Poupe.me — a identidade visual dele foi criada do zero, a partir de desenhos no papel e referências de cores.

O que eu quero aprender e seguir no projeto é a próxima versão: colocar uma tela de login e integrar um banco de dados, para que cada usuário tenha sua própria conta e seu progresso salvo, sem precisar ter a aplicação instalada no seu computador.

## Autor
Fernando Hollanda — [GitHub](https://github.com/ZerderGun) · [LinkedIn](https://linkedin.com/in/fernando-hollanda-736498178)
