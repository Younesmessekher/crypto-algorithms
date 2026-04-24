import os

algorithms = {
    'cesar': 'scripts_algo.classical.cesar',
    'affine': 'scripts_algo.classical.affine',
    'hill': 'scripts_algo.classical.hill',
    'vigenere': 'scripts_algo.classical.vigenere',
    'substitution': 'scripts_algo.classical.substitution',
    'aes': 'scripts_algo.symmetric.aes',
    'des': 'scripts_algo.symmetric.des',
    'tripledes': 'scripts_algo.symmetric.tripledes',
    'rc4': 'scripts_algo.symmetric.rc4',
    'rsa': 'scripts_algo.asymmetric.rsa',
    'elgamal': 'scripts_algo.asymmetric.elgamal'
}

def main():
    print("Choisissez un algorithme :")
    for key in algorithms:
        print(f"- {key}")
    algo = input("Algorithme : ").lower()
    if algo not in algorithms:
        print("Algorithme inconnu.")
        return
    
    mode = input("Mode (e pour chiffrer, d pour déchiffrer) : ").lower()
    if mode not in ['e', 'd']:
        print("Mode invalide.")
        return
    
    text = input("Texte : ")
    
    module = __import__(algorithms[algo], fromlist=['execute'])
    result = module.execute(text, mode)
    print(f"Résultat : {result}")

if __name__ == "__main__":
    main()