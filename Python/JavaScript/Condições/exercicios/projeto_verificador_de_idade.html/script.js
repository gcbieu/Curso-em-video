function verificador(){
    const button = document.getElementById('verificar')
    const resp = document.getElementById('resp')
    const INano = document.getElementById('anos')
    const img = document.getElementById('imagem')
    const data = new Date()
    const anoAtual = data.getFullYear()
    const sexo = document.querySelectorAll('input[name="sexo"]')

    button.addEventListener("click", () => {
    const anos = INano.value
    const idade = anoAtual - anos
  if(anos === "" || anos > anoAtual){
    img.src="assets/OIP.webp"
    resp.innerText = `Ano invalido!`
    return;
  }
    switch(true) {
        case sexo[0].checked:
            if (idade <= 11){
                //Criança
            img.src="assets/kid_boy.jpg"
            resp.innerText = (`Detectamos Criança do sexo masculino com ${idade} anos`)
            } else if(idade < 18){
                //Adolescente
            img.src="assets/ado-boy.jpg"
            resp.innerText = (`Detectamos adolescente do sexo masculino com ${idade} anos`)
            } else if (idade >= 18){
                //Adulto
            img.src="assets/adulto-boy.jpg"
            resp.innerText = (`Detectamos adulto do sexo masculino com ${idade} anos`)
            } else if (idade >= 60){
                //Idoso
            img.src="assets/idoso.jpg"
            resp.innerText = (`Detectamos idoso do sexo masculino com ${idade} anos`)
            }
        break;

        case sexo[1].checked:
            if (idade <= 11){
                //Criança
            img.src="assets/kid_girl.jpg"
            resp.innerText = (`Detectamos Criança do sexo feminino com ${idade} anos`)
            } else if(idade < 18){
                //Adolescente
            img.src="assets/ado-girl.jpg"
            resp.innerText = (`Detectamos adolescente do sexo feminino com ${idade} anos`)
            } else if (idade >= 18){
                //Adulto
            img.src="assets/adulto-girl.jpg"
            resp.innerText = (`Detectamos adulto do sexo feminino com ${idade} anos`)
            } else if (idade >= 60){
                //Idoso
            img.src="assets/idosa.jpg"
            resp.innerText = (`Detectamos idoso do sexo feminino com ${idade} anos`)
            }
            break;

            default:
                resp.innerText = (`Selecione o sexo`)
                break;
    }
    
    })
}