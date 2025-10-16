from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.tabbedpanel import TabbedPanel
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
import math

class CalculateurCourroiesTrapezoidales:
    def __init__(self):
        self._initialiser_tables_normatives()
    
    def _initialiser_tables_normatives(self):
        # Tables normatives (version simplifiée pour mobile)
        self.K_s_table = {
            "uniforme": {"0-6h": 1.0, "6-16h": 1.2, "16-24h": 1.4, "continu": 1.6},
            "legers_chocs": {"0-6h": 1.1, "6-16h": 1.3, "16-24h": 1.5, "continu": 1.8},
            "chocs_eleves": {"0-6h": 1.2, "6-16h": 1.4, "16-24h": 1.7, "continu": 2.1}
        }
        
        self.diametres_primitifs = {
            "Z": [50, 56, 63, 71, 75, 80, 90, 100, 112, 125, 132, 140],
            "A": [75, 80, 85, 90, 95, 100, 106, 112, 121, 125, 132, 140, 150, 160],
            "B": [125, 132, 140, 150, 160, 170, 180, 200, 224, 250, 280, 315],
            "C": [200, 212, 224, 236, 250, 265, 280, 300, 315, 335, 355, 400]
        }

    def calculer_transmission(self, P, N_d, N_D, type_service, duree_service):
        try:
            # Calculs simplifiés pour l'exemple
            K_s = self.K_s_table[type_service][duree_service]
            P_s = float(P) * K_s
            
            # Section automatique
            section = "A" if P_s < 10 else "B"
            
            # Diamètres
            d_p = self.diametres_primitifs[section][2]
            D_p = d_p / (float(N_D) / float(N_d))
            
            # Arrondir D_p
            D_p = min(self.diametres_primitifs[section], key=lambda x: abs(x - D_p))
            
            # Vitesse
            V = (math.pi * float(N_d) * d_p) / 60000
            
            # Entraxe
            a = (D_p + d_p) * 1.5
            
            # Longueur
            L_p = 2 * a + 1.57 * (D_p + d_p) + ((D_p - d_p) ** 2) / (4 * a)
            
            # Nombre de courroies (simplifié)
            n_c = max(1, math.ceil(P_s / 3))
            
            return {
                'success': True,
                'section': section,
                'd_p': d_p,
                'D_p': D_p,
                'a': round(a),
                'L_p': round(L_p),
                'n_c': n_c,
                'V': round(V, 2),
                'P_s': round(P_s, 2),
                'K_s': K_s
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}

class InputField(BoxLayout):
    def __init__(self, label_text, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = 50
        
        self.add_widget(Label(text=label_text, size_hint_x=0.5))
        self.input = TextInput(multiline=False, size_hint_x=0.5)
        self.add_widget(self.input)

class CourroieApp(TabbedPanel):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.calculateur = CalculateurCourroiesTrapezoidales()
        self.do_default_tab = False
        
        # Onglet Calcul
        calcul_tab = BoxLayout(orientation='vertical')
        self.setup_calcul_tab(calcul_tab)
        self.add_widget(calcul_tab)
        
        # Onglet Aide
        aide_tab = BoxLayout(orientation='vertical')
        self.setup_aide_tab(aide_tab)
        self.add_widget(aide_tab)

    def setup_calcul_tab(self, layout):
        # Titre
        layout.add_widget(Label(text='Calculateur de Courroies', size_hint_y=0.1))
        
        # ScrollView pour les champs de saisie
        scroll = ScrollView()
        form_layout = BoxLayout(orientation='vertical', size_hint_y=None)
        form_layout.bind(minimum_height=form_layout.setter('height'))
        
        # Champs de saisie
        self.P_input = InputField("Puissance (kW):")
        self.N_d_input = InputField("Vitesse petite poulie (tr/min):")
        self.N_D_input = InputField("Vitesse grande poulie (tr/min):")
        
        # Spinners pour les sélections
        type_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=50)
        type_layout.add_widget(Label(text="Type service:", size_hint_x=0.5))
        self.type_spinner = Spinner(
            text='uniforme',
            values=('uniforme', 'legers_chocs', 'chocs_eleves'),
            size_hint_x=0.5
        )
        type_layout.add_widget(self.type_spinner)
        
        duree_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=50)
        duree_layout.add_widget(Label(text="Durée service:", size_hint_x=0.5))
        self.duree_spinner = Spinner(
            text='6-16h',
            values=('0-6h', '6-16h', '16-24h', 'continu'),
            size_hint_x=0.5
        )
        duree_layout.add_widget(self.duree_spinner)
        
        # Ajout des widgets
        form_layout.add_widget(self.P_input)
        form_layout.add_widget(self.N_d_input)
        form_layout.add_widget(self.N_D_input)
        form_layout.add_widget(type_layout)
        form_layout.add_widget(duree_layout)
        
        scroll.add_widget(form_layout)
        layout.add_widget(scroll)
        
        # Bouton calculer
        btn_calculer = Button(text='CALCULER', size_hint_y=0.1)
        btn_calculer.bind(on_press=self.calculer)
        layout.add_widget(btn_calculer)
        
        # Zone résultats
        self.result_label = Label(
            text='Résultats apparaîtront ici...',
            size_hint_y=0.3,
            text_size=(Window.width - 20, None)
        )
        layout.add_widget(self.result_label)

    def setup_aide_tab(self, layout):
        aide_text = """
Calculateur de Courroies Trapézoïdales

📋 Instructions:
1. Entrez la puissance en kW
2. Entrez les vitesses en tr/min
3. Sélectionnez le type de service
4. Cliquez sur CALCULER

📊 Types de service:
- Uniforme: Machines stables
- Légers chocs: Variations modérées
- Chocs élevés: Variations brutales

⏰ Durée de service:
- 0-6h: Service léger
- 6-16h: Service normal
- 16-24h: Service intensif
- Continu: Service permanent

Développé pour ingénieurs mécaniques
        """
        aide_label = Label(text=aide_text, text_size=(Window.width - 20, None))
        scroll = ScrollView()
        scroll.add_widget(aide_label)
        layout.add_widget(scroll)

    def calculer(self, instance):
        try:
            P = self.P_input.input.text
            N_d = self.N_d_input.input.text
            N_D = self.N_D_input.input.text
            
            if not P or not N_d or not N_D:
                self.result_label.text = "❌ Veuillez remplir tous les champs"
                return
                
            result = self.calculateur.calculer_transmission(
                P, N_d, N_D,
                self.type_spinner.text,
                self.duree_spinner.text
            )
            
            if result['success']:
                result_text = f"""
✅ RÉSULTATS DU CALCUL:

📊 Données d'entrée:
Puissance: {P} kW
N_d: {N_d} tr/min
N_D: {N_D} tr/min
Type: {self.type_spinner.text}
Durée: {self.duree_spinner.text}

🎯 Résultats:
Section: {result['section']}
d_p: {result['d_p']} mm
D_p: {result['D_p']} mm
Entraxe: {result['a']} mm
Longueur: {result['L_p']} mm
Vitesse: {result['V']} m/s
Nombre courroies: {result['n_c']}
P_s: {result['P_s']} kW
K_s: {result['K_s']}
                """
                self.result_label.text = result_text
            else:
                self.result_label.text = f"❌ Erreur: {result['error']}"
                
        except Exception as e:
            self.result_label.text = f"❌ Erreur: {str(e)}"

class CourroieMobileApp(App):
    def build(self):
        self.title = "Calculateur Courroies"
        return CourroieApp()

if __name__ == '__main__':
    CourroieMobileApp().run()