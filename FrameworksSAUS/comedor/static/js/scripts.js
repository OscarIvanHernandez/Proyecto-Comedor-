document.addEventListener("DOMContentLoaded", function () {
  const sidebar = document.getElementById("sidebar");
  const content = document.getElementById("content");
  const footer = document.querySelector("footer");
  const sidebarCollapse = document.getElementById("sidebarCollapse");

  sidebarCollapse.addEventListener("click", function () {
    toggleClass(sidebar, "active");
    toggleClass(content, "active-content");
    toggleClass(footer, "active-footer");
  });

  // Cierra los submenús al hacer clic fuera del menú
  document.addEventListener("click", function (event) {
    if (!event.target.closest("#sidebar") && sidebar.classList.contains("active")) {
      closeSubmenus();
    }
  });

  // Obtén todos los botones del submenú
  const submenuButtons = document.querySelectorAll("#sidebar button[data-bs-toggle='collapse']");

  // Agrega un manejador de clic para cada botón del submenú
  submenuButtons.forEach(function (button) {
    button.addEventListener("click", function () {
      // Cierra todos los submenús anteriores
      closeSubmenus();
    });
  });

  function closeSubmenus() {
    const activeSubmenus = document.querySelectorAll("#sidebar .collapse.show");
    activeSubmenus.forEach(function (submenu) {
      submenu.classList.remove("show");
    });
  }

  const textarea = document.getElementById('textarea');
  const previewDiv = document.getElementById('markdown-preview');

  function updatePreview() {
    const markdownText = textarea.value;
    const htmlText = marked(markdownText);
    previewDiv.innerHTML = htmlText;
  }

  textarea.addEventListener('input', function () {
    resizeTextarea();
    updatePreview();
  });

  window.addEventListener('load', function () {
    resizeTextarea();
    updatePreview();
  });

  function resizeTextarea() {
    textarea.style.height = 'auto';
    textarea.style.height = (textarea.scrollHeight) + 'px';
  }

  // Resto del código
});

document.addEventListener('DOMContentLoaded', function () {
  const table = document.getElementById('navigableTable');

  // Obtener el número de filas y columnas
  const numRows = table.rows.length;
  const numCols = table.rows[0].cells.length;

  // Agregar eventos para la navegación con teclado
  const inputs = document.querySelectorAll('.navigable-input');
  inputs.forEach(input => {
    input.addEventListener('keydown', navigateTable);
  });

  function navigateTable(event) {
    const currentInput = event.target;
    const currentRow = currentInput.parentNode.parentNode.rowIndex; // Obtener el índice de la fila
    const currentCol = currentInput.parentNode.cellIndex; // Obtener el índice de la columna

    let nextInput;

    switch (event.key) {
      case 'ArrowUp':
        nextInput = getNavigableInput(currentRow - 1, currentCol);
        break;
      case 'ArrowRight':
        nextInput = getNavigableInput(currentRow, currentCol + 1);
        break;
      case 'ArrowDown':
        nextInput = getNavigableInput(currentRow + 1, currentCol);
        break;
      case 'ArrowLeft':
        nextInput = getNavigableInput(currentRow, currentCol - 1);
        break;
    }

    if (nextInput) {
      nextInput.focus();
    }
  }

  function getNavigableInput(row, col) {
    // Verificar límites de la tabla
    if (row >= 0 && row < numRows && col >= 0 && col < numCols) {
      return document.querySelector(`.navigable-input[data-row="${row}"][data-col="${col}"]`);
    } else {
      return null;
    }
  }
});

function toggleClass(element, className) {
  element.classList.toggle(className);
}

