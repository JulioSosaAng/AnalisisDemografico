import pandas as pd

def calculate_demographic_data(print_data=True):
    # 1. Leer los datos del archivo CSV
    df = pd.read_csv('adult.data.csv')

    # Pregunta 1: ¿Cuántas personas de cada raza están representadas?
    # value_counts() cuenta las ocurrencias de cada valor único en la columna 'race'
    race_count = df['race'].value_counts()

    # Pregunta 2: ¿Cuál es la edad promedio de los hombres?
    # Filtramos donde 'sex' es 'Male', seleccionamos la columna 'age' y sacamos la media
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # Pregunta 3: ¿Cuál es el porcentaje de personas que tienen un grado de licenciatura (Bachelors)?
    total_people = len(df)
    bachelors_count = len(df[df['education'] == 'Bachelors'])
    percentage_bachelors = round((bachelors_count / total_people) * 100, 1)

    # Pregunta 4 y 5: Educación avanzada vs. no avanzada
    # Definimos qué es educación avanzada
    advanced_education = ['Bachelors', 'Masters', 'Doctorate']
    
    # Filtramos el DataFrame en dos grupos
    higher_education = df[df['education'].isin(advanced_education)]
    lower_education = df[~df['education'].isin(advanced_education)] # El ~ significa "NO" (negación)

    # Porcentaje de educación avanzada que gana >50K
    higher_education_rich = round(
        (len(higher_education[higher_education['salary'] == '>50K']) / len(higher_education)) * 100, 1
    )

    # Porcentaje de educación NO avanzada que gana >50K
    lower_education_rich = round(
        (len(lower_education[lower_education['salary'] == '>50K']) / len(lower_education)) * 100, 1
    )

    # Pregunta 6: ¿Cuál es el mínimo número de horas que una persona trabaja por semana?
    min_work_hours = df['hours-per-week'].min()

    # Pregunta 7: ¿Qué porcentaje de personas que trabajan el mínimo de horas ganan >50K?
    # Primero aislamos a los que trabajan el mínimo de horas
    min_workers = df[df['hours-per-week'] == min_work_hours]
    # Luego calculamos el porcentaje de esos que ganan >50K
    rich_percentage = round(
        (len(min_workers[min_workers['salary'] == '>50K']) / len(min_workers)) * 100, 1
    )

    # Pregunta 8 y 9: ¿Qué país tiene el porcentaje más alto de personas que ganan >50K?
    # Contamos cuántas personas hay en total por país
    country_counts = df['native-country'].value_counts()
    # Contamos cuántas personas RICAS (>50K) hay por país
    country_rich_counts = df[df['salary'] == '>50K']['native-country'].value_counts()
    
    # Calculamos el porcentaje: (ricos por país / total por país) * 100
    country_percentage = (country_rich_counts / country_counts) * 100
    
    # idxmax() nos da la etiqueta (nombre del país) del valor máximo
    highest_earning_country = country_percentage.idxmax()
    # max() nos da el valor numérico de ese porcentaje máximo
    highest_earning_country_percentage = round(country_percentage.max(), 1)

    # Pregunta 10: Identifica la ocupación más popular para quienes ganan >50K en India.
    # Filtramos por país 'India' y salario '>50K', luego contamos ocupaciones y sacamos la más frecuente
    top_IN_occupation = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]['occupation'].value_counts().idxmax()

    # DO NOT MODIFY BELOW THIS LINE
    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
