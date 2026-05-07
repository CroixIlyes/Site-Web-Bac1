import unittest
from mobility import create_app

class TestRoutes(unittest.TestCase):

    def setUp(self): #préparation des test_routes
        app = create_app()
        self.client = app.test_client()

    def test_about(self): # Test de la page about
        response = self.client.get("/about")
        self.assertEqual(response.status_code, 200)

    def test_Ilyes(self): # Test de la page Ilyes
        response = self.client.get("/Ilyes")
        self.assertEqual(response.status_code, 200)

    def test_Safwene(self): # Test de la page Safwène
        response = self.client.get("/Safwene")
        self.assertEqual(response.status_code, 200)

    def test_Nada(self): # Test de la page Nada
        response = self.client.get("/Nada")
        self.assertEqual(response.status_code, 200)

    def test_Emeline(self): # Test de la page Émeline
        response = self.client.get("/Emeline")
        self.assertEqual(response.status_code, 200)

    def test_calculator_get(self): # Test de la page Calculator sans interaction utilisateur
        response = self.client.get("/calculator")
        self.assertEqual(response.status_code, 200)

    def test_emissions_get(self): # Test de la page Emission sans interaction utilisateur
        response = self.client.get("/emissions")
        self.assertEqual(response.status_code, 200)
    def test_requetes_get(self): # Test de la page Requete sans interaction utilisateur
        response = self.client.get("/requetes") 
        self.assertEqual(response.status_code, 200)
    def test_statistique_get(self): # Test de la page Statistique sans interaction utilisateur
        response = self.client.get("/statistique")
        self.assertEqual(response.status_code, 200)
    def test_graph_get(self): # Test de la page des graphique
        response = self.client.get("/graph")
        self.assertEqual(response.status_code, 200)
    def test_graph_get(self): # Test de la page des graphique 1
        response = self.client.get("/graph1")
        self.assertEqual(response.status_code, 200)
    def test_graph_get(self): # Test de la page des graphique 2
        response = self.client.get("/graph2")
        self.assertEqual(response.status_code, 200)
    def test_graph_get(self): # Test de la page des graphique 3
        response = self.client.get("/graph3")
        self.assertEqual(response.status_code, 200)
    def test_graph_get(self): # Test de la page des graphique 4
        response = self.client.get("/graph4")
        self.assertEqual(response.status_code, 200)


#
# Test des pages avec interaction utilisateur
#

    def test_calculator_post1(self):
        response = self.client.post("/calculator", data={'airport1': 'UTK', 'airport2': 'OCA'})
        self.assertEqual(response.status_code, 405)

    def test_calculator_post2(self):
        response = self.client.post("/calculator", data={'airport1': 'UTK', 'airport2': 'LIP'})
        self.assertEqual(response.status_code, 405)

    def test_calculator_post3(self):
        response = self.client.post("/calculator", data={'airport1': 'UTK', 'airport2': 'LGG'})
        self.assertEqual(response.status_code, 405)

    def test_emissions_post(self):
        response = self.client.post("/emissions", data={'airport1': 'UTK', 'airport2': 'OCA', 'airplane': '100'})
        self.assertEqual(response.status_code, 405)

    def test_emissions_post2(self):
        response = self.client.post("/emissions", data={'airport1': 'CDG', 'airport2': 'LHR', 'airplane': '320'})
        self.assertEqual(response.status_code, 405)

    def test_emissions_post3(self):
        response = self.client.post("/emissions", data={'airport1': 'XXX', 'airport2': 'YYY', 'airplane': '320'})
        self.assertEqual(response.status_code, 405)
