#se importan las librerias
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
import dash_bootstrap_components as dbc
import pandas as pd


# DATAFRAMES PARA GRAFICAR
#se carga el dataset
#se debe ajustar la ruta según la ubicación real del archivo
df = pd.read_csv('Datos/DataVentas.csv')

#se filtran los datos por año para mejor manejo de los graficos
df20 = df[df['Year']==2020]
df21 = df[df['Year']==2021]
df22 = df[df['Year']==2022]
####
#se agrupan los datos por sucursal y zona para una mejor vista de la info especifica en los gráficos
df20n = df20[df20['Zona']=='Norte']
df21n = df21[df21['Zona']=='Norte']
df22n = df22[df22['Zona']=='Norte']

df20nS = df20n.groupby('Sucursal').sum()['Venta'].reset_index()
df21nS = df21n.groupby('Sucursal').sum()['Venta'].reset_index()
df22nS = df22n.groupby('Sucursal').sum()['Venta'].reset_index()
####
df20c = df20[df20['Zona']=='Centro']
df21c = df21[df21['Zona']=='Centro']
df22c = df22[df22['Zona']=='Centro']

df20cS = df20c.groupby('Sucursal').sum()['Venta'].reset_index()
df21cS = df21c.groupby('Sucursal').sum()['Venta'].reset_index()
df22cS = df22c.groupby('Sucursal').sum()['Venta'].reset_index()
####
df20g = df20[df20['Zona']=='Golfo']
df21g = df21[df21['Zona']=='Golfo']
df22g = df22[df22['Zona']=='Golfo']

df20gS = df20g.groupby('Sucursal').sum()['Venta'].reset_index()
df21gS = df21g.groupby('Sucursal').sum()['Venta'].reset_index()
df22gS = df22g.groupby('Sucursal').sum()['Venta'].reset_index()
####
df20s = df20[df20['Zona']=='Sur']
df21s = df21[df21['Zona']=='Sur']
df22s = df22[df22['Zona']=='Sur']

df20sS = df20s.groupby('Sucursal').sum()['Venta'].reset_index()
df21sS = df21s.groupby('Sucursal').sum()['Venta'].reset_index()
df22sS = df22s.groupby('Sucursal').sum()['Venta'].reset_index()

### GRAFICAS EXTERNAS A CALLBACK

#funcion para crear grafico sunburst, si el dataframe está vacío,
#se crea un gráfico vacío con un mensaje "sin datos disponibles"

def grafica1(dfAux1):
    # Verificar si el DataFrame está vacío
    if dfAux1.empty:
        # Crear figura vacía
        fig = px.sunburst()
        fig.update_layout(
            title="Sin datos disponibles",
            font=dict(family="Courier New, monospace", size=14, color="RebeccaPurple"),
            height=700
        )
        return fig
    
    gAux1 = px.sunburst(
        data_frame=dfAux1,
        path=['Sucursal', 'Mes'],
        values='Venta',
        color='Venta'
    )
    gAux1.update_traces(marker=dict(line=dict(color='purple', width=1)))
    gAux1.update_layout(
        title="Zona y sucursal",
        font=dict(family="Courier New, monospace", size=14, color="RebeccaPurple"),
        height=700
    )
    return gAux1

##funciones para crear graficos de barras, si el dataframe está vacío,
#se crea un gráfico vacío con un mensaje "sin datos disponibles"
def grafica2(dfAux2):
    # Verificar si el DataFrame está vacío
    if dfAux2.empty:
        fig = px.bar()
        fig.update_layout(
            title="Sin datos disponibles",
            font=dict(family="Courier New, monospace", size=14, color="RebeccaPurple"),
            height=350,
            autosize=True,
            margin=dict(l=40, r=40, t=60, b=40)
        )
        return fig
    
    gAux2 = px.bar(
        data_frame=dfAux2,
        x='Mes',
        y='Venta',
        color='Mes'
    )
    gAux2.update_layout(
        title="Sucursal por Mes",
        xaxis_title="Mes",
        yaxis_title="Ventas",
        font=dict(family="Courier New, monospace", size=14, color="RebeccaPurple"),
        height=350,
        autosize=True,
        margin=dict(l=40, r=40, t=60, b=40)
    )
    return gAux2


#funcion para crear grafico de linea, si el dataframe está vacío,
#se crea un gráfico vacío con un mensaje "sin datos disponibles"
def grafica3(dfAux3):
    # Verificar si el DataFrame está vacío
    if dfAux3.empty:
        fig = px.line()
        fig.update_layout(
            title="Sin datos disponibles",
            font=dict(family="Courier New, monospace", size=14, color="RebeccaPurple"),
            height=350,
            autosize=True,
            margin=dict(l=40, r=40, t=60, b=40)
        )
        return fig
    
    gAux3 = px.line(
        data_frame=dfAux3,
        x='Mes',
        y='Venta',
        markers=True
    )
    gAux3.update_traces(
        line=dict(dash="dot", width=4, color="red"),
        marker=dict(color="darkblue", size=6, opacity=0.8)
    )
    gAux3.update_layout(
        title="Sucursal por mes",
        font=dict(family="Courier New, monospace", size=14, color="RebeccaPurple"),
        height=350,
        autosize=True,
        margin=dict(l=40, r=40, t=60, b=40)
    )
    return gAux3

#### GRAFICA EXTERNA A CALLBACK

#se inicializa la aplicación Dash con Bootstrap para estilos
# CREAR APLICACIÓN
dash_app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# CREAR CONTENEDOR PRINCIPAL
dash_app.layout = dbc.Container(
    [
        # Región 1: Encabezado
        dbc.Row(
            [
                dbc.Col(
                    html.H4("TABLERO DE VISUALIZACIÓN DE VENTAS ANUALES",
                            className="text-center text-primary mb-2"),
                    width={'size': 12, 'offset': 0, 'order': 1},
                    className="bg-light border"
                )
            ]
        ),

#seccion de filtros y graficos. los drpdowns permiten seleccionar el año y la zona,
# y los gráficos se actualizan en función de estas selecciones
        # Región 2: Visualizar gráficos
        dbc.Row(
            [
                dbc.Col(
                    [
                        dbc.Row(
                            dbc.Col(
                                html.H6("Selecciona el Año",
                                        className="text-center text-success mb-2"),
                                width={'size': 12, 'offset': 0}
                            )
                        ),
                        dbc.Row(
                            dbc.Col(
                                dcc.Dropdown(
                                    id='let_Year',
                                    options=[{'label': x, 'value': x}
                                            for x in sorted(df['Year'].unique())],
                                    value=2020,
                                    multi=False,
                                    clearable=False,  # Agregado para evitar valores None
                                    style={'text-align': 'left', 'color': 'black'}
                                ),
                                width={'size': 12, 'offset': 0}
                            )
                        ),
                        dbc.Row(
                            dbc.Col(
                                html.H6("Selecciona la Zona",
                                        className="text-center text-success mb-2"),
                                width={'size': 12, 'offset': 0}
                            )
                        ),
                        dbc.Row(
                            dbc.Col(
                                dcc.Dropdown(
                                    id='let_Zona',
                                    options=[{'label': x, 'value': x}
                                            for x in sorted(df['Zona'].unique())],
                                    value='Norte',
                                    multi=False,
                                    clearable=False,  # Agregado para evitar valores None
                                    style={'text-align': 'left', 'color': 'black'}
                                ),
                                width={'size': 12, 'offset': 0}
                            )
                        ),
                    ],
                    width={'size': 3, 'offset': 0, 'order': 1}
                ),
                dbc.Col(
                    dcc.Graph(id='glsb'),  # Gráfico principal sunburst
                    width={'size': 5, 'offset': 0, 'order': 2}
                ),
                dbc.Col([
                    html.Div([
                        dcc.Dropdown(
                            id='Drop1Suc',
                            multi=False,
                            value='Matamoros',
                            clearable=False,
                            options=[{'label': x, 'value': x}
                                    for x in sorted(df['Sucursal'].unique())],
                            style={'margin-bottom': '10px'}
                        ),
                        dcc.Graph(id='g2bar', config={'displayModeBar': False})
                    ], style={'margin-bottom': '20px'}),
                    html.Div([
                        dcc.Dropdown(
                            id='Drop2Suc',
                            multi=False,
                            value='Matamoros',
                            clearable=False,
                            options=[{'label': x, 'value': x}
                                    for x in sorted(df['Sucursal'].unique())],
                            style={'margin-bottom': '10px'}
                        ),
                        dcc.Graph(id='g3line', config={'displayModeBar': False})
                    ])
                ], width={'size': 4, 'offset': 0, 'order': 3})
            ]
        )
    ],
    fluid=True  # FLUID: elimina los márgenes laterales
)

#callback para actualizar los gráficos según las selecciones de año, zona y sucursales
# FUNCIÓN DE CALLBACK
@dash_app.callback(
    [
        Output(component_id='glsb', component_property='figure'),
        Output(component_id='g2bar', component_property='figure'),
        Output(component_id='g3line', component_property='figure'),
    ],
    [
        Input(component_id='let_Year', component_property='value'),
        Input(component_id='let_Zona', component_property='value'),
        Input(component_id='Drop1Suc', component_property='value'),
        Input(component_id='Drop2Suc', component_property='value'),
    ]
)
def graficos(SYear, SZona, SSuc1, SSuc2):
    #se validan los valores de entrada para evitar errores
    #si el user no selecciona un año o una zona, se retornan gráficos por defecto
    # Validar que los inputs no sean None
    if SYear is None or SZona is None:
        # Retornar gráficos por defecto
        return grafica1(df20n), grafica2(df20n[df20n['Sucursal'] == 'Matamoros']), grafica3(df20n[df20n['Sucursal'] == 'Matamoros'])
    
    # Inicializar variables con valores por defecto
    gl = grafica1(df20n)  # Gráfico por defecto
    g2 = grafica2(df20n[df20n['Sucursal'] == 'Matamoros'])
    g3 = grafica3(df20n[df20n['Sucursal'] == 'Matamoros'])
    
    #se asignan valores por defecto a las sucursales si no hay selección
    # Asegurar que SSuc1 y SSuc2 tengan valores por defecto si son None
    if SSuc1 is None:
        SSuc1 = 'Matamoros'
    if SSuc2 is None:
        SSuc2 = 'Matamoros'
    
    
    #el sig bloque selecciona los dataframes según la zona y el año
    #es repetitivo, pero necesario para manejar los diferentes casos
    if SZona == 'Norte':
        if SYear == 2020:
            if SSuc1 == 'Matamoros': df1 = df20n[df20n['Sucursal'] == 'Matamoros']
            elif SSuc1 == 'Reynosa': df1 = df20n[df20n['Sucursal'] == 'Reynosa']
            elif SSuc1 == 'Nuevo Laredo': df1 = df20n[df20n['Sucursal'] == 'Nuevo Laredo']
            else: df1 = df20n[df20n['Sucursal'] == SSuc1]

            if SSuc2 == 'Matamoros': df2 = df20n[df20n['Sucursal'] == 'Matamoros']
            elif SSuc2 == 'Reynosa': df2 = df20n[df20n['Sucursal'] == 'Reynosa']
            elif SSuc2 == 'Nuevo Laredo': df2 = df20n[df20n['Sucursal'] == 'Nuevo Laredo']
            else: df2 = df20n[df20n['Sucursal'] == SSuc2]

            gl = grafica1(df20n)
            g2 = grafica2(df1)
            g3 = grafica3(df2)

        elif SYear == 2021:
            if SSuc1 == 'Matamoros': df1 = df21n[df21n['Sucursal'] == 'Matamoros']
            elif SSuc1 == 'Reynosa': df1 = df21n[df21n['Sucursal'] == 'Reynosa']
            elif SSuc1 == 'Nuevo Laredo': df1 = df21n[df21n['Sucursal'] == 'Nuevo Laredo']
            else: df1 = df21n[df21n['Sucursal'] == SSuc1]

            if SSuc2 == 'Matamoros': df2 = df21n[df21n['Sucursal'] == 'Matamoros']
            elif SSuc2 == 'Reynosa': df2 = df21n[df21n['Sucursal'] == 'Reynosa']
            elif SSuc2 == 'Nuevo Laredo': df2 = df21n[df21n['Sucursal'] == 'Nuevo Laredo']
            else: df2 = df21n[df21n['Sucursal'] == SSuc2]

            gl = grafica1(df21n)
            g2 = grafica2(df1)
            g3 = grafica3(df2)

        elif SYear == 2022:
            if SSuc1 == 'Matamoros': df1 = df22n[df22n['Sucursal'] == 'Matamoros']
            elif SSuc1 == 'Reynosa': df1 = df22n[df22n['Sucursal'] == 'Reynosa']
            elif SSuc1 == 'Nuevo Laredo': df1 = df22n[df22n['Sucursal'] == 'Nuevo Laredo']
            else: df1 = df22n[df22n['Sucursal'] == SSuc1]

            if SSuc2 == 'Matamoros': df2 = df22n[df22n['Sucursal'] == 'Matamoros']
            elif SSuc2 == 'Reynosa': df2 = df22n[df22n['Sucursal'] == 'Reynosa']
            elif SSuc2 == 'Nuevo Laredo': df2 = df22n[df22n['Sucursal'] == 'Nuevo Laredo']
            else: df2 = df22n[df22n['Sucursal'] == SSuc2]

            gl = grafica1(df22n)
            g2 = grafica2(df1)
            g3 = grafica3(df2)

    elif SZona == 'Centro':
        if SYear == 2020:
            if SSuc1 == 'Mante': df1 = df20c[df20c['Sucursal'] == 'Mante']
            elif SSuc1 == 'Victoria': df1 = df20c[df20c['Sucursal'] == 'Victoria']
            else: df1 = df20c[df20c['Sucursal'] == SSuc1]

            if SSuc2 == 'Mante': df2 = df20c[df20c['Sucursal'] == 'Mante']
            elif SSuc2 == 'Victoria': df2 = df20c[df20c['Sucursal'] == 'Victoria']
            else: df2 = df20c[df20c['Sucursal'] == SSuc2]

            gl = grafica1(df20c)
            g2 = grafica2(df1)
            g3 = grafica3(df2)

        elif SYear == 2021:
            if SSuc1 == 'Mante': df1 = df21c[df21c['Sucursal'] == 'Mante']
            elif SSuc1 == 'Victoria': df1 = df21c[df21c['Sucursal'] == 'Victoria']
            else: df1 = df21c[df21c['Sucursal'] == SSuc1]

            if SSuc2 == 'Mante': df2 = df21c[df21c['Sucursal'] == 'Mante']
            elif SSuc2 == 'Victoria': df2 = df21c[df21c['Sucursal'] == 'Victoria']
            else: df2 = df21c[df21c['Sucursal'] == SSuc2]

            gl = grafica1(df21c)
            g2 = grafica2(df1)
            g3 = grafica3(df2)

        elif SYear == 2022:
            if SSuc1 == 'Mante': df1 = df22c[df22c['Sucursal'] == 'Mante']
            elif SSuc1 == 'Victoria': df1 = df22c[df22c['Sucursal'] == 'Victoria']
            else: df1 = df22c[df22c['Sucursal'] == SSuc1]

            if SSuc2 == 'Mante': df2 = df22c[df22c['Sucursal'] == 'Mante']
            elif SSuc2 == 'Victoria': df2 = df22c[df22c['Sucursal'] == 'Victoria']
            else: df2 = df22c[df22c['Sucursal'] == SSuc2]

            gl = grafica1(df22c)
            g2 = grafica2(df1)
            g3 = grafica3(df2)
        
    elif SZona == 'Golfo':
        if SYear == 2020:
            if SSuc1 == 'Madero': df1 = df20g[df20g['Sucursal'] == 'Madero']
            elif SSuc1 == 'Tampico': df1 = df20g[df20g['Sucursal'] == 'Tampico']
            elif SSuc1 == 'Altamira': df1 = df20g[df20g['Sucursal'] == 'Altamira']
            elif SSuc1 == 'Tuxpan': df1 = df20g[df20g['Sucursal'] == 'Tuxpan']
            elif SSuc1 == 'Poza Rica': df1 = df20g[df20g['Sucursal'] == 'Poza Rica']
            else: df1 = df20g[df20g['Sucursal'] == SSuc1]

            if SSuc2 == 'Madero': df2 = df20g[df20g['Sucursal'] == 'Madero']
            elif SSuc2 == 'Tampico': df2 = df20g[df20g['Sucursal'] == 'Tampico']
            elif SSuc2 == 'Altamira': df2 = df20g[df20g['Sucursal'] == 'Altamira']
            elif SSuc2 == 'Tuxpan': df2 = df20g[df20g['Sucursal'] == 'Tuxpan']
            elif SSuc2 == 'Poza Rica': df2 = df20g[df20g['Sucursal'] == 'Poza Rica']
            else: df2 = df20g[df20g['Sucursal'] == SSuc2]

            gl = grafica1(df20g)
            g2 = grafica2(df1)
            g3 = grafica3(df2)

        elif SYear == 2021:
            if SSuc1 == 'Madero': df1 = df21g[df21g['Sucursal'] == 'Madero']
            elif SSuc1 == 'Tampico': df1 = df21g[df21g['Sucursal'] == 'Tampico']
            elif SSuc1 == 'Altamira': df1 = df21g[df21g['Sucursal'] == 'Altamira']
            elif SSuc1 == 'Tuxpan': df1 = df21g[df21g['Sucursal'] == 'Tuxpan']
            elif SSuc1 == 'Poza Rica': df1 = df21g[df21g['Sucursal'] == 'Poza Rica']
            else: df1 = df21g[df21g['Sucursal'] == SSuc1]

            if SSuc2 == 'Madero': df2 = df21g[df21g['Sucursal'] == 'Madero']
            elif SSuc2 == 'Tampico': df2 = df21g[df21g['Sucursal'] == 'Tampico']
            elif SSuc2 == 'Altamira': df2 = df21g[df21g['Sucursal'] == 'Altamira']
            elif SSuc2 == 'Tuxpan': df2 = df21g[df21g['Sucursal'] == 'Tuxpan']
            elif SSuc2 == 'Poza Rica': df2 = df21g[df21g['Sucursal'] == 'Poza Rica']
            else: df2 = df21g[df21g['Sucursal'] == SSuc2]

            gl = grafica1(df21g)
            g2 = grafica2(df1)
            g3 = grafica3(df2)

        elif SYear == 2022:
            if SSuc1 == 'Madero': df1 = df22g[df22g['Sucursal'] == 'Madero']
            elif SSuc1 == 'Tampico': df1 = df22g[df22g['Sucursal'] == 'Tampico']
            elif SSuc1 == 'Altamira': df1 = df22g[df22g['Sucursal'] == 'Altamira']
            elif SSuc1 == 'Tuxpan': df1 = df22g[df22g['Sucursal'] == 'Tuxpan']
            elif SSuc1 == 'Poza Rica': df1 = df22g[df22g['Sucursal'] == 'Poza Rica']
            else: df1 = df22g[df22g['Sucursal'] == SSuc1]

            if SSuc2 == 'Madero': df2 = df22g[df22g['Sucursal'] == 'Madero']
            elif SSuc2 == 'Tampico': df2 = df22g[df22g['Sucursal'] == 'Tampico']
            elif SSuc2 == 'Altamira': df2 = df22g[df22g['Sucursal'] == 'Altamira']
            elif SSuc2 == 'Tuxpan': df2 = df22g[df22g['Sucursal'] == 'Tuxpan']
            elif SSuc2 == 'Poza Rica': df2 = df22g[df22g['Sucursal'] == 'Poza Rica']
            else: df2 = df22g[df22g['Sucursal'] == SSuc2]

            gl = grafica1(df22g)
            g2 = grafica2(df1)
            g3 = grafica3(df2)
        
    elif SZona == 'Sur':
        if SYear == 2020:
            if SSuc1 == 'VeracruzPuerto': df1 = df20s[df20s['Sucursal'] == 'VeracruzPuerto']
            elif SSuc1 == 'Coatzacoalcos': df1 = df20s[df20s['Sucursal'] == 'Coatzacoalcos']
            elif SSuc1 == 'Minatitlan': df1 = df20s[df20s['Sucursal'] == 'Minatitlan']
            elif SSuc1 == 'Jalapa': df1 = df20s[df20s['Sucursal'] == 'Jalapa']
            else: df1 = df20s[df20s['Sucursal'] == SSuc1]

            if SSuc2 == 'VeracruzPuerto': df2 = df20s[df20s['Sucursal'] == 'VeracruzPuerto']
            elif SSuc2 == 'Coatzacoalcos': df2 = df20s[df20s['Sucursal'] == 'Coatzacoalcos']
            elif SSuc2 == 'Minatitlan': df2 = df20s[df20s['Sucursal'] == 'Minatitlan']
            elif SSuc2 == 'Jalapa': df2 = df20s[df20s['Sucursal'] == 'Jalapa']
            else: df2 = df20s[df20s['Sucursal'] == SSuc2]

            gl = grafica1(df20s)
            g2 = grafica2(df1)
            g3 = grafica3(df2)

        elif SYear == 2021:
            if SSuc1 == 'VeracruzPuerto': df1 = df21s[df21s['Sucursal'] == 'VeracruzPuerto']
            elif SSuc1 == 'Coatzacoalcos': df1 = df21s[df21s['Sucursal'] == 'Coatzacoalcos']
            elif SSuc1 == 'Minatitlan': df1 = df21s[df21s['Sucursal'] == 'Minatitlan']
            elif SSuc1 == 'Jalapa': df1 = df21s[df21s['Sucursal'] == 'Jalapa']
            else: df1 = df21s[df21s['Sucursal'] == SSuc1]

            if SSuc2 == 'VeracruzPuerto': df2 = df21s[df21s['Sucursal'] == 'VeracruzPuerto']
            elif SSuc2 == 'Coatzacoalcos': df2 = df21s[df21s['Sucursal'] == 'Coatzacoalcos']
            elif SSuc2 == 'Minatitlan': df2 = df21s[df21s['Sucursal'] == 'Minatitlan']
            elif SSuc2 == 'Jalapa': df2 = df21s[df21s['Sucursal'] == 'Jalapa']
            else: df2 = df21s[df21s['Sucursal'] == SSuc2]

            gl = grafica1(df21s)
            g2 = grafica2(df1)
            g3 = grafica3(df2)

        elif SYear == 2022:
            if SSuc1 == 'VeracruzPuerto': df1 = df22s[df22s['Sucursal'] == 'VeracruzPuerto']
            elif SSuc1 == 'Coatzacoalcos': df1 = df22s[df22s['Sucursal'] == 'Coatzacoalcos']
            elif SSuc1 == 'Minatitlan': df1 = df22s[df22s['Sucursal'] == 'Minatitlan']
            elif SSuc1 == 'Jalapa': df1 = df22s[df22s['Sucursal'] == 'Jalapa']
            else: df1 = df22s[df22s['Sucursal'] == SSuc1]

            if SSuc2 == 'VeracruzPuerto': df2 = df22s[df22s['Sucursal'] == 'VeracruzPuerto']
            elif SSuc2 == 'Coatzacoalcos': df2 = df22s[df22s['Sucursal'] == 'Coatzacoalcos']
            elif SSuc2 == 'Minatitlan': df2 = df22s[df22s['Sucursal'] == 'Minatitlan']
            elif SSuc2 == 'Jalapa': df2 = df22s[df22s['Sucursal'] == 'Jalapa']
            else: df2 = df22s[df22s['Sucursal'] == SSuc2]

            gl = grafica1(df22s)
            g2 = grafica2(df1)
            g3 = grafica3(df2)

    return gl, g2, g3

#aqui se inicializa el servidor, al ejecutar el script, se inicia la aplicación Dash
#se usa el modo debug para facilitar el desarrollo y la depuración
#inicializar el servidor
if __name__ == '__main__':
    dash_app.run(debug=True, port=8050)