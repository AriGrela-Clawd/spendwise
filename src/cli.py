#!/usr/bin/env python3
"""
spendwise - Seguimiento de gastos personales con categorías y reportes mensuales

Uso básico:
    spendwise add "Nombre del item" --category personal
    spendwise list
    spendwise delete 1
"""
import argparse
from .database import init_db
from .core import add_item, list_items, delete_item

def main():
    init_db()
    p = argparse.ArgumentParser(description='📦 spendwise - Seguimiento de gastos personales con categorías y reportes mensuales')
    s = p.add_subparsers(dest='cmd')
    
    a = s.add_parser('add', help='Agregar item')
    a.add_argument('name', help='Nombre del item')
    a.add_argument('--category', default='general', help='Categoría')
    
    l = s.add_parser('list', help='Listar items')
    l.add_argument('--category', help='Filtrar por categoría')
    
    d = s.add_parser('delete', help='Eliminar item')
    d.add_argument('id', type=int, help='ID del item')
    
    args = p.parse_args()
    
    if args.cmd == 'add':
        iid = add_item(args.name, args.category)
        print(f"✅ Item #{iid}: {args.name}")
    elif args.cmd == 'list':
        items = list_items(args.category)
        if not items:
            print("📭 No hay items")
            return
        for i in items:
            print(f"#{i[0]} [{i[2]}] {i[1]} ({i[3][:10]})")
    elif args.cmd == 'delete':
        delete_item(args.id)
        print(f"🗑️  Item #{args.id} eliminado")
    else:
        p.print_help()

if __name__ == '__main__':
    main()
