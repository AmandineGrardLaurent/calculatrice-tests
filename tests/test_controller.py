from calculate.operators import Operators
from calculate import view

from calculate.controller import Controller

# vérifie que le programme ne tourne pas dans une boucle infinie lorsque l'on choisit le 5
def test_quit_without_infinite_loop(mocker):
    sut = Controller()
    mock = mocker.patch('calculate.view.View.get_user_input',
        return_value = 5)


# vérifie que l'addition fonctionne correctement dans le controller
def test_addition(mocker):
    # Résultat attendu
    expected_value = 1.0

    # Création du Controller
    sut = Controller()

    mock = mocker.patch('calculate.view.View.get_user_input')

    # Mock de la saisie utilisateur
    # "1" -> choix de l'opération (addition)
    # "10+10" -> expression à calculer
    # "5" -> quitter (fin de boucle)
    mock.side_effect = ["1", "10+10", "5"]

    # Mock de l'addition
    # On remplace le vrai calcul par une valeur fixe (expected_value)
    mocker.patch('calculate.operators.Operators.addition',
        return_value = expected_value)
    
    # Mock de l'affichage
    mocker.patch('calculate.view.View.continue_message')

    # Execution du Controller
    sut.run()

    # Vérification des résultats
    assert sut.result == expected_value

def test_substraction(mocker):
    expected_value = 2.0
    sut = Controller()
    mock = mocker.patch('calculate.view.View.get_user_input')
    mock.side_effect = ["2", "10-10", "5"]
    mocker.patch('calculate.operators.Operators.substraction',
        return_value = expected_value)
    mocker.patch('calculate.view.View.continue_message')

    sut.run()
    assert sut.result == expected_value

def test_multiplication(mocker):
    expected_value = 3.0
    sut = Controller()
    mock = mocker.patch('calculate.view.View.get_user_input')
    mock.side_effect = ["3", "10*10", "5"]
    mocker.patch('calculate.operators.Operators.multiplication',
        return_value = expected_value)
    mocker.patch('calculate.view.View.continue_message')

    sut.run()
    assert sut.result == expected_value

def test_division(mocker):
    expected_value = 4.0
    sut = Controller()
    mock = mocker.patch('calculate.view.View.get_user_input')
    mock.side_effect = ["4", "10/10", "5"]
    mocker.patch('calculate.operators.Operators.division',
        return_value = expected_value)
    mocker.patch('calculate.view.View.continue_message')

    sut.run()
    assert sut.result == expected_value

