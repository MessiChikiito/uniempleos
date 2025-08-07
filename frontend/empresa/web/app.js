const API_EMPRESAS = "http://localhost:8000/empresas/";

function mostrarSeccion(id) {
    document.querySelectorAll(".seccion").forEach(s => s.style.display = "none");
    document.getElementById(id).style.display = "block";
}

document.getElementById("formEmpresa").addEventListener("submit", async (e) => {
    e.preventDefault();
    const data = {
        nombre: document.getElementById("nombre").value,
        descripcion: document.getElementById("descripcion").value,
        calificacion: parseInt(document.getElementById("calificacion").value),
        fecha_creacion: document.getElementById("fecha").value,
    };

    await fetch(API_EMPRESAS, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data),
    });

    alert("Empresa creada exitosamente.");
    listarEmpresas();
    mostrarSeccion('lista');
});

async function listarEmpresas() {
    const res = await fetch(API_EMPRESAS);
    const empresas = await res.json();
    const lista = document.getElementById("listaEmpresas");
    lista.innerHTML = "";
    empresas.forEach((e) => {
        const li = document.createElement("li");
        li.textContent = `${e.id}: ${e.nombre} - Calificación: ${e.calificacion} - Fecha: ${e.fecha_creacion}`;
        lista.appendChild(li);
    });
}

async function buscarEmpresa() {
    const id = document.getElementById("idEmpresa").value;
    const res = await fetch(API_EMPRESAS + id);
    if (res.ok) {
        const e = await res.json();
        document.getElementById("nombreE").value = e.nombre;
        document.getElementById("descripcionE").value = e.descripcion;
        document.getElementById("calificacionE").value = e.calificacion;
        document.getElementById("fechaE").value = e.fecha_creacion;
        alert("Empresa cargada para edición.");
    } else {
        alert("Empresa no encontrada.");
    }
}

async function actualizarEmpresa() {
    const id = document.getElementById("idEmpresa").value;
    const data = {
        nombre: document.getElementById("nombreE").value,
        descripcion: document.getElementById("descripcionE").value,
        calificacion: parseInt(document.getElementById("calificacionE").value),
        fecha_creacion: document.getElementById("fechaE").value,
    };

    await fetch(API_EMPRESAS + id, {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data),
    });

    alert("Empresa actualizada.");
    listarEmpresas();
    mostrarSeccion('lista');
}

async function eliminarEmpresa() {
    const id = document.getElementById("idEmpresa").value;
    await fetch(API_EMPRESAS + id, { method: "DELETE" });
    alert("Empresa eliminada.");
    listarEmpresas();
    mostrarSeccion('lista');
}

listarEmpresas();
mostrarSeccion('crear');
