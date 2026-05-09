import unittest
from main import FileAttenteDriveIn


class TestFileAttenteDriveIn(unittest.TestCase):

    def setUp(self):
        self.file = FileAttenteDriveIn()
    # TEST AJOUT
    def test_ajouter_commande(self):
        self.file.ajouter_nouvelle_cmd("101", "Burger", 50)

        self.assertFalse(self.file.est_vide())
        self.assertEqual(self.file.taille(), 1)
        self.assertEqual(self.file.head.n_cmd, "101")
    # TEST TRAITEMENT
    def test_traitement_commande(self):
        self.file.ajouter_nouvelle_cmd("101", "Burger", 50)
        self.file.ajouter_nouvelle_cmd("102", "Pizza", 70)

        servie = self.file.traitement()

        self.assertEqual(servie.n_cmd, "101")
        self.assertEqual(self.file.head.n_cmd, "102")
        self.assertEqual(self.file.taille(), 1)

    def test_traitement_file_vide(self):
        with self.assertRaises(ValueError):
            self.file.traitement()
    # TEST ANNULATION
    def test_annuler_commande(self):
        self.file.ajouter_nouvelle_cmd("101", "Burger", 50)
        self.file.ajouter_nouvelle_cmd("102", "Pizza", 70)

        self.file.annuler_cmd("102")

        self.assertEqual(self.file.taille(), 1)
        self.assertEqual(self.file.head.n_cmd, "101")

    def test_annuler_premiere_commande(self):
        self.file.ajouter_nouvelle_cmd("101", "Burger", 50)
        self.file.ajouter_nouvelle_cmd("102", "Pizza", 70)

        self.file.annuler_cmd("101")

        self.assertEqual(self.file.head.n_cmd, "102")
        self.assertEqual(self.file.taille(), 1)

    def test_annuler_commande_inexistante(self):
        self.file.ajouter_nouvelle_cmd("101", "Burger", 50)

        with self.assertRaises(ValueError):
            self.file.annuler_cmd("999")
    # TEST APERCU
    def test_apercu(self):
        self.file.ajouter_nouvelle_cmd("101", "Burger", 50)
        self.file.ajouter_nouvelle_cmd("102", "Pizza", 70)

        resultat = self.file.apercu()

        self.assertEqual(len(resultat), 2)
        self.assertIn("101", resultat[0])
        self.assertIn("102", resultat[1])
    # TEST EST VIDE
    def test_est_vide(self):
        self.assertTrue(self.file.est_vide())

        self.file.ajouter_nouvelle_cmd("101", "Burger", 50)

        self.assertFalse(self.file.est_vide())

    # TAILLE
   
    def test_taille(self):
        self.assertEqual(self.file.taille(), 0)

        self.file.ajouter_nouvelle_cmd("101", "Burger", 50)
        self.file.ajouter_nouvelle_cmd("102", "Pizza", 70)

        self.assertEqual(self.file.taille(), 2)


if __name__ == "__main__":
    unittest.main()