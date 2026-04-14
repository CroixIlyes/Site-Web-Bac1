import unittest
import mobility.emissions
import random
class EmissionTestCase (unittest.TestCase):

    def test_distance(self):
        # Un angle de 1 Radian intercept un arc de longueur égal au rayon
        # Nous prenons deux points distants d'un angle de 1 radian
        expected = 6378
        a1 = (0, 0)
        a2 = (0, 57.2958)
        actual = mobility.emissions.distance(a1[0], a1[1], a2[0], a2[1])
        self.assertAlmostEqual(actual, expected,delta=1,msg=f'Erreur générale, la valeur({actual}) est trop différente de {expected}')
    def test_distance_complet(self):
        # Génération des distances de 1000-21000 km
        a1 = (0, 0)
        for i in range(1,21):
            a2 = (0,8.983*i)
            expected = i*1000
            actual = mobility.emissions.distance(a1[0],a1[1],a2[0],a2[1])
            self.assertAlmostEqual(actual,expected,delta=1,msg=f"Erreur générale, la valeur({actual}) est trop différente de {expected}")
    def test_emission(self):
        expected = 72.45
        a_CRL = (50.46,4.45) #Nous allons prendre l'exemple de l'aéroport de Charleroi au début
        b_TNG = (35.7,-5.9) 
        distance_a_b = mobility.emissions.distance(a_CRL[0],a_CRL[1],b_TNG[0],b_TNG[1])
        engine_heavy = 2
        actual = mobility.emissions.emission(distance_a_b,engine_heavy)
        self.assertAlmostEqual(actual,expected,delta=1,msg=f"Erreur générale, la valeur({actual}) est trop différente de {expected}")

    def test_emission_complet(self):
        # Génération de distance de 1000 à 100000 km
        const = 6.3
        for i in range(1,100):
            distance_controlee = i*1000
            list_engines = [1,2.5,5,12]
            engine = random.choice(list_engines)
            expected = (distance_controlee/800)*engine*const
            actual = mobility.emissions.emission(distance_controlee,list_engines.index(engine))
            self.assertAlmostEqual(actual,expected,delta=1, 
                                   msg= f"Erreur générale, la valeur({actual}) est trop différente de {expected}, la distance était de {distance_controlee} Km et le moteur est un tier {engine}")          
if __name__ == '__main__':
    unittest.main(verbosity=2)