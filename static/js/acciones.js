
// Confirmación para eliminar registros

document.querySelectorAll('.btn-eliminar').forEach(boton => {

    boton.addEventListener('click', function(e) {

        if (!confirm('¿Estás seguro de que deseas eliminar este helado?')) {

            e.preventDefault();

        }

    });

});
