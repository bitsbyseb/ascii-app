import flet as ft
from os import getcwd
from os.path import join


def main(page:ft.Page):
    page.window.maximized = True
    page.title = "Ascii App"
    page.scroll = "adaptive"

    output_result = ft.Text(value="",size=20)
    ascii_codes_list = ft.DataTable(columns=[
        ft.DataColumn(ft.Text("Caracter")),
        ft.DataColumn(ft.Text("Codigo Ascii (Decimal)"),numeric=True),
        ft.DataColumn(ft.Text("Codigo Ascii (Hexadecimal)")),
        ft.DataColumn(ft.Text("Tipo")),
        ft.DataColumn(ft.Text("Descripcion")),
    ])

    def get_char_description(code: int) -> str:
        control_names = {
            0: "NUL (Nulo)",
            1: "SOH (Inicio de encabezado)",
            2: "STX (Inicio de texto)",
            3: "ETX (Fin de texto)",
            4: "EOT (Fin de transmisión)",
            5: "ENQ (Consulta)",
            6: "ACK (Confirmación)",
            7: "BEL (Campana)",
            8: "BS (Retroceso)",
            9: "TAB (Tabulación horizontal)",
            10: "LF (Salto de línea)",
            11: "VT (Tabulación vertical)",
            12: "FF (Avance de página)",
            13: "CR (Retorno de carro)",
            14: "SO (Shift Out)",
            15: "SI (Shift In)",
            16: "DLE (Escape de enlace de datos)",
            17: "DC1 (Control de dispositivo 1)",
            18: "DC2 (Control de dispositivo 2)",
            19: "DC3 (Control de dispositivo 3)",
            20: "DC4 (Control de dispositivo 4)",
            21: "NAK (Confirmación negativa)",
            22: "SYN (Sincronía inactiva)",
            23: "ETB (Fin de bloque de transmisión)",
            24: "CAN (Cancelar)",
            25: "EM (Fin de medio)",
            26: "SUB (Sustituto)",
            27: "ESC (Escape)",
            28: "FS (Separador de archivo)",
            29: "GS (Separador de grupo)",
            30: "RS (Separador de registro)",
            31: "US (Separador de unidad)",
            127: "DEL (Borrar)"
    }   

        if code in control_names:
            return control_names[code]
        
        if code == 32:
            return "Espacio"
        
        if 33 <= code <= 126:
            return chr(code)
        
        return "Desconocido"

    
    def get_kind_of_char(code:int):
        normal_characters = (33,127)
        control_no_printable = (0,31)

        if code >= normal_characters[0] and code < normal_characters[1]:
            return "Normal/Imprimibles"
        
        if code >= control_no_printable[0] and code < control_no_printable[1]:
            return "Control/No Imprimibles"

        if code == 127:
            return "Control (Del)" 
        
        if code == 32:
            return "Normal/Imprimible (Espacio)"
        
        return None


    def generate_ascii_items(text:str):
        items:list[ft.DataRow] = []

        for char in text:
            ascii_code = ord(char)
            hex_ascii_code = hex(ascii_code)
            items.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(char)),
                        ft.DataCell(ft.Text(ascii_code)),
                        ft.DataCell(ft.Text(hex_ascii_code)),
                        ft.DataCell(ft.Text(get_kind_of_char(ascii_code))),
                        ft.DataCell(ft.Text(get_char_description(ascii_code))),
                    ]
                )
            )
        return items

    def on_change_input(e:ft.ControlEvent):
        value = e.data

        if value == "":
            output_result.value = ""
            ascii_codes_list.rows = []
            page.update()
            return

        value_arr = [chr(ord(char) + 1) for char in value]
        output_result.value = "".join(value_arr)
        ascii_codes_list.rows = generate_ascii_items(value)
        page.update()

    def on_submit_changes(_:ft.ControlEvent):
        data = output_result.value
        if data == None or data == "":
            return
        
        with open(join(getcwd(),'arqcomp.txt'),'w') as file:
            file.write(data)

    app_title = ft.Container(content=ft.Text("Ascii App",size=45),alignment=ft.alignment.center)
    input_field = ft.TextField(label="Input",text_size=25,on_change=on_change_input,label_style=ft.TextStyle(size=25))
    ascii_codes_title = ft.Container(content=ft.Text("Ascii Codes:",size=30),alignment=ft.alignment.center_left)
    result_title = ft.Container(content=ft.Text("Result:",size=30),alignment=ft.alignment.center_left)

    table_container = ft.Container(
                content=ft.ListView(
                    controls=[ascii_codes_list],
                    expand=True,
                    auto_scroll=False
                ),
                width=page.width,
                height=400,
                alignment=ft.alignment.top_center,
    )

    centered_table = ft.Row(
        controls=[table_container],
        alignment="center"
    )

    page.add(
        app_title,
        input_field,
        result_title,
        output_result,
        ft.Container(
            content=ft.ElevatedButton(text="Save File",width=120,height=60,style=ft.ButtonStyle(
                text_style=ft.TextStyle(size=20),
            ),on_click=on_submit_changes),
            alignment=ft.alignment.center
        ),
        ascii_codes_title,
        centered_table
        )

ft.app(main)