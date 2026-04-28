
/**
 * enviar la imagen al backend y mostra resultado
 */
document.getElementById("form").addEventListener("submit", async function (e) {
    e.preventDefault();

    let fileInput = document.querySelector("input[type='file']");
/**validar que se suba un archivo */
    if (!fileInput.files.length) {
        alert("Selecciona una imagen");
        return;
    }

    let formData = new FormData(this);
    /**enviar la petcion al backend */
    let res = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    let data = await res.json();
    
/**mostar los resultados */
    let list = document.getElementById("result");
    list.innerHTML = "";

    data.forEach(tag => {
        let li = document.createElement("li");
        li.textContent = tag;
        list.appendChild(li);
    });
});

document.getElementById("result").innerHTML = "<li>Cargando...</li>";

/**muestra el nombre de la imagen seleccionda */
const input = document.getElementById("imageInput");
const fileNameText = document.getElementById("fileName");

input.addEventListener("change", function () {
    const file = this.files[0];

    if (file) {
        fileNameText.textContent = "Archivo seleccionado: " + file.name;
    } else {
        fileNameText.textContent = "";
    }
});