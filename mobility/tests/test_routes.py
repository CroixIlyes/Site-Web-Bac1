import unittest
from mobility import create_app

class TestRoutes(unittest.TestCase):

    def setUp(self):
        app = create_app()
        self.client = app.test_client()

    def test_about(self):
        response = self.client.get("/about")
        self.assertEqual(response.status_code, 200)

    def test_Ilyes(self):
        response = self.client.get("/Ilyes")
        self.assertEqual(response.status_code, 200)

    def test_Safwene(self):
        response = self.client.get("/Safwene")
        self.assertEqual(response.status_code, 200)

    def test_Nada(self):
        response = self.client.get("/Nada")
        self.assertEqual(response.status_code, 200)

    def test_Emeline(self):
        response = self.client.get("/Emeline")
        self.assertEqual(response.status_code, 200)

    def test_calculator_get(self):
        response = self.client.get("/calculator")
        self.assertEqual(response.status_code, 200)

    def test_emissions_get(self): #test la page sans interaction de utilis...
        response = self.client.get("/emissions")
        self.assertEqual(response.status_code, 200)
    def test_requetes_get(self):
        response = self.client.get("/requete")
        self.assertEqual(response.status_code, 404)
    def test_statistique_get(self):
        response = self.client.get("/statistique")
        self.assertEqual(response.status_code, 200)
    def test_emissions_post(self): #maintenant on test la page lorsque ya interaction
        response = self.client.post("/emissions", data={'airport_de_depart': 'UTK', 'airport_darriver': 'OCA', 'aircraft': '100'})
        self.assertEqual(response.status_code, 405)

    def test_emissions_post2(self):
        response = self.client.post("/emissions", data={'airport_de_depart': 'CDG', 'airport_darriver': 'LHR', 'aircraft': '320'})
        self.assertEqual(response.status_code, 405)

    def test_emissions_post2(self):
        response = self.client.post("/emissions", data={'airport_de_depart': 'XXX', 'airport_darriver': 'YYY', 'aircraft': '320'})
        self.assertEqual(response.status_code, 405)