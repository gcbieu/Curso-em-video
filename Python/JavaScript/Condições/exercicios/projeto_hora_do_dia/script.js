function carregar (){
const msg = document.getElementById('msg')
const img = document.getElementById('imagem')
const data = new Date()
const hora = data.getHours()
msg.innerText = `Agora são ${hora} horas.`

if (hora >= 0 && hora < 12){
    //bom dia!
    img.src="assets/manha.jpg"
        document.body.style.background = '#b3d2cd'
} else if (hora >= 12 && hora <= 18){
    //boa tarde!
    img.src="assets/tarde.jpg"
        document.body.style.background = '#e18e18'
} else{
    //boa noite!
    img.src="assets/noite.jpg"
       document.body.style.background = '#060606'
}
}