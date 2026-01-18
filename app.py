import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
from data import get_covid_data

# Get data
df = get_covid_data()

# Create app
app = dash.Dash(__name__)

# Simple Layout
app.layout = html.Div([
    
    # Title
    html.H1("🦠 COVID-19 Dashboard", style={'textAlign': 'center'}),
    html.Hr(),
    
    # Global Stats (4 boxes in one line)
    html.Div([
        html.Div([html.H4("Total Cases"), html.H2(f"{df['cases'].sum():,}")], 
                 style={'width': '23%', 'display': 'inline-block', 'textAlign': 'center', 
                        'backgroundColor': 'lightblue', 'padding': '20px', 'margin': '5px'}),
        
        html.Div([html.H4("Deaths"), html.H2(f"{df['deaths'].sum():,}")], 
                 style={'width': '23%', 'display': 'inline-block', 'textAlign': 'center',
                        'backgroundColor': 'lightcoral', 'padding': '20px', 'margin': '5px'}),
        
        html.Div([html.H4("Recovered"), html.H2(f"{df['recovered'].sum():,}")], 
                 style={'width': '23%', 'display': 'inline-block', 'textAlign': 'center',
                        'backgroundColor': 'lightgreen', 'padding': '20px', 'margin': '5px'}),
        
        html.Div([html.H4("Active"), html.H2(f"{df['active'].sum():,}")], 
                 style={'width': '23%', 'display': 'inline-block', 'textAlign': 'center',
                        'backgroundColor': 'lightyellow', 'padding': '20px', 'margin': '5px'}),
    ]),
    
    html.Br(),
    
    # Dropdown
    html.Label("Select Country:", style={'fontSize': '18px', 'fontWeight': 'bold'}),
    dcc.Dropdown(id='country-dropdown', 
                 options=[{'label': c, 'value': c} for c in sorted(df['country'].unique())],
                 value='USA', style={'width': '50%'}),
    
    html.Br(),
    
    # Country Stats
    html.Div(id='country-stats'),
    
    html.Br(),
    
    # Two Charts
    dcc.Graph(id='bar-chart'),
    dcc.Graph(id='pie-chart')
    
], style={'padding': '20px', 'backgroundColor': '#f0f0f0'})


# Callback 1: Update country stats
@app.callback(Output('country-stats', 'children'), Input('country-dropdown', 'value'))
def update_stats(country):
    data = df[df['country'] == country].iloc[0]
    return html.Div([
        html.H3(f"📍 {country}"),
        html.P(f"Cases: {data['cases']:,} | Deaths: {data['deaths']:,} | Recovered: {data['recovered']:,}")
    ], style={'textAlign': 'center', 'backgroundColor': 'white', 'padding': '15px'})


# Callback 2: Update bar chart
@app.callback(Output('bar-chart', 'figure'), Input('country-dropdown', 'value'))
def update_bar(country):
    top10 = df.nlargest(10, 'cases')
    fig = px.bar(top10, x='country', y='cases', title='Top 10 Countries', color='cases')
    return fig


# Callback 3: Update pie chart
@app.callback(Output('pie-chart', 'figure'), Input('country-dropdown', 'value'))
def update_pie(country):
    data = df[df['country'] == country].iloc[0]
    fig = px.pie(values=[data['recovered'], data['deaths'], data['active']], 
                 names=['Recovered', 'Deaths', 'Active'],
                 title=f'{country} Distribution')
    return fig


# Run
if __name__ == '__main__':
    app.run(debug=True)