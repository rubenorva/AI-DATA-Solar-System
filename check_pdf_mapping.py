import sys
sys.stdout.reconfigure(encoding='utf-8')
import json

with open('master_clean_data_en.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

people = data['people']
db_names = [p['name'].lower() for p in people]

pdf_names = [
    # Sun & MOLs
    'Ivan Velazco', 'Luis Martinez', 'Guillermo Hernandez', 'Julio Ramirez',
    # AI & Insights
    'Ricardo Haro', 'Somnath Deshmukh', 'Edgardo Martinez', 'Daniel Grimaldo',
    'Tanushree Dutta', 'Evian Jose Alexis Inclan Laureano', 'Shriram Balaji Govindasamy Rajagopalan',
    'Himanshu Kumar', 'Martin Rodrigo Martinez Rodriguez', 'Nishank Pareek',
    'Sergio Arturo Moreno Almirudis', 'Raul Alonso Villarreal Rangel', 'Hector Duran',
    'Eleazar Martinez', 'Felipe Gutierrez', 'Kamlesh Gupta',
    # Data Ops
    'Omar Sanchez', 'Jorge Aguilera', 'Erick Gerardo Chavarria Gonzalez',
    'Fernando Anaya Villalvazo', 'Canseco Victor Manuel Hernandez Diez',
    'Saadid Ali Martin Rubio Placeres', 'Frida Martinez Flores', 'Erick Barragan Gamboa',
    'Adrian Avila Olmos', 'Daira Yunuen Vergara Celis', 'Tamara Hernandez Alvarado',
    'Gabriel Castellanos Morales', 'Daniela Carreon Roiz', 'Laura Patricia Garcia Tiscareno',
    # Data Eng
    'Carlos Nakid Gil', 'Surya Rajendra', 'Elias Hernandez', 'Shashi Ranjan',
    'Jorge Granados Ortiz', 'Prashant Nilayam', 'Adhithya Ramados', 'Leonardo Amaretto',
    'Alonso Zepeda Echavarria', 'Alberto Macias Alcibar', 'Ramon Alejandro Reza Erivez',
    'David Eduardo Castanedo Varela', 'Erick Carmona Jimenez', 'Rosa Elena Ayala Fuentes',
    # Enablers
    'Marco Pina', 'Anaid Garcia', 'Alejandra Pina', 'Anahi Jimenez', 'Ix-chel Cabanas',
    'Gamariel Lopez Izizaga', 'Judy Esperanza Montero Zapata', 'Luis Andres Arreola Gonzalez',
    'Tamara Montserrat Diaz Gomez', 'Damaris Flores Albores', 'Rafael Hernandez Martinez',
    'Santiago Alvarez Valdivia', 'Oscar Munoz Sanchez', 'Luis David Cardenas Cisneros',
    'Javier Adolfo Pacheco Sanchez', 'Alejandra Hernandez Jaramillo', 'Diego Coglievina Diaz',
    'Carolina Arciga Lara', 'Mario Alberto Gonzalez Valdez', 'Oscar Lopez Acevedo',
    'Angel Ruben Ortega Vazquez', 'Araceli Paola Malagon Sanchez', 'Cristian Gonzalez Ramirez',
    'Alexis Uribe Trujillo', 'Carolina Martin Guzman', 'Felipe Manuel Escudero Juarez',
    'Mariana Moreno Martinez', 'Paola Jacqueline Morales Santamaria', 'Carolina Lucas Dophe',
    'Emmanuel Jimenez Soriano', 'Ernesto Ulises Romero Delgado', 'Miguel Angel Santillan Ochoa',
    'Tomas Aguilar Rodriguez', 'Aide Paola Rios Rivero', 'Arturo David Gutierrez Juarez',
    'Pablo Eduardo Lopez Alonso', 'Pamela Esquivel'
]

print(f"Checking {len(pdf_names)} people from official organigram PDF in Main DB:")
matched = 0
for name in pdf_names:
    first_last = name.lower().split()
    # Check if first and last name appear in db_names
    found = False
    for db_n in db_names:
        if all(part in db_n for part in first_last[:2]):
            found = True
            break
    if found:
        matched += 1
    else:
        print(f"  ❌ Not found in DB: {name}")

print(f"Matched {matched}/{len(pdf_names)} from PDF!")
