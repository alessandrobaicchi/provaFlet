import flet as ft

# Setting
def main(page: ft.Page):
    mytext = ft.Text("Ciao da TdP 2026", size = 24, color = "red")
    page.controls.append(mytext)
    page.update()

    mytxt2 = ft.Text("Un sottotitolo per il mio programma")
    page.add(mytxt2)

    row1 = ft.Row([ft.Text("Colonna 1"), ft.Text("Colonna 2"), ft.Text("Colonna 3")],
                  alignment = ft.MainAxisAlignment.CENTER)
    page.add(row1)


ft.app(target = main)
