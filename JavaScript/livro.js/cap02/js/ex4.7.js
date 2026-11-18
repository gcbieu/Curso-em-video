const prompt = require("prompt-sync")()
const pessoas = Number (prompt("Nª de pessoas: "))
const peixes = Number (prompt("Nª de peixes: "))
let pagar
if (peixes <= pessoas) {
    pagar = pessoas * 20
} else {
    pagar = (pessoas * 20) + ((peixes - pessoas) * 12)
}
console.log(`O valor a pagar é R$ ${pagar.toFixed(2)}`)