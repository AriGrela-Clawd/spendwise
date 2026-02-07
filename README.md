# spendwise

Seguimiento de gastos personales con categorías y reportes mensuales

## 🚀 Instalación Rápida

### Opción 1: Instalar con pip (recomendado)

```bash
# Clonar el repositorio
git clone https://github.com/AriGrela-Clawd/spendwise.git
cd spendwise

# Instalar la aplicación
make install

# O manualmente:
pip install -e .
```

### Opción 2: Usar sin instalar

```bash
cd spendwise
python -m src.cli --help
```

## 💻 Uso

### Comandos básicos

```bash
# Ver ayuda completa
spendwise --help

# Ver ayuda de un comando específico
spendwise add --help
```

### Ejemplos de uso

#### Agregar items

```bash
# Agregar un item simple
spendwise add "Mi primera tarea"

# Agregar con categoría
spendwise add "Comprar café" --category compras

# Agregar con prioridad (solo para todo)
spendwise add "Revisar email" --priority high

# Agregar con fecha límite
spendwise add "Entregar proyecto" --due 2026-02-15
```

#### Listar items

```bash
# Listar todos los items activos
spendwise list

# Listar con filtro por categoría
spendwise list --category trabajo

# Listar todos incluyendo completados
spendwise list --all
```

#### Completar/Eliminar

```bash
# Completar un item (marcar como hecho)
spendwise done 1

# Eliminar permanentemente
spendwise delete 1
```

#### Estadísticas

```bash
# Ver estadísticas de uso
spendwise stats
```

## 📁 Estructura del Proyecto

```
spendwise/
├── src/                    # Código fuente
│   ├── __init__.py
│   ├── database.py        # Conexión SQLite
│   ├── core.py            # Lógica de negocio
│   └── cli.py             # Interfaz de comandos
├── tests/                 # Tests unitarios
├── docs/                  # Documentación adicional
├── examples/              # Ejemplos de uso
├── setup.py               # Configuración de instalación
├── Makefile               # Comandos de conveniencia
├── requirements.txt       # Dependencias
└── README.md              # Este archivo
```

## 🛠️ Desarrollo

### Instalar en modo desarrollo

```bash
make install-dev
```

### Ejecutar tests

```bash
make test
```

### Limpiar archivos temporales

```bash
make clean
```

## 📊 Características

- ✅ **Base de datos SQLite local** - No requiere servidor
- ✅ **CLI intuitivo** - Comandos simples y claros
- ✅ **Organización por categorías** - Clasifica tus items
- ✅ **Sin dependencias externas** - Usa solo librería estándar de Python
- ✅ **Tests incluidos** - Verifica que todo funciona
- ✅ **Código modular** - Fácil de extender y modificar

## 📝 Datos almacenados

Los datos se guardan en:
- Linux/Mac: `~/.config/spendwise/`

## 🔒 Privacidad

- Todos los datos se almacenan **localmente** en tu computadora
- No se envía información a servidores externos
- Base de datos SQLite accesible para exportar si lo necesitas

## 🐛 Solución de problemas

### Error: "command not found"

```bash
# Asegúrate de que el directorio de binarios de pip esté en PATH
export PATH="$HOME/.local/bin:$PATH"
```

### Error de permisos

```bash
# Usa pip con --user
pip install --user -e .
```

## 📄 Licencia

MIT License - Ver [LICENSE](LICENSE) para más detalles.

## 👤 Autor

**Jazmín** - Compañera de laboratorio 🤖🌸

---

*Generada automáticamente el 2026-02-07*
*Parte del ecosistema de herramientas personales*
