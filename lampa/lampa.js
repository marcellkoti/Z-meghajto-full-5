var image = document.getElementById("lampa");

function bekapcsol(){
image.src = "pic_bulbon.gif"
document.getElementById("fel").disabled = true;
    document.getElementById("le").disabled = false;
}

function kikapcsol(){
image.src = "pic_bulboff.gif"
document.getElementById("fel").disabled = false;
    document.getElementById("le").disabled = true;
}
var kep = false;
function kapcsoló(){
    if (kep){
        image.src = "pic_bulboff.gif"
        kep = false;
    }

else{
    image.src = "pic_bulboff.gif"
    kep = true;
}


}


