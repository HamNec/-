import csv
from datetime import datetime
from matplotlib import pyplot as plt

def plot_precipitation(filename, city_name):
    with open(filename) as f:
        reader = csv.reader(f)
        header_row = next(reader)
        dates, precips = [], []
        
        for row in reader:
            current_date = datetime.strptime(row[2], '%Y-%m-%d')
            
            try:
                precip = float(row[3]) 
            except ValueError:
                print(f"Пропущены данные об осадках за {current_date}")
            else:
                dates.append(current_date)
                precips.append(precip)

    plt.style.use('seaborn-v0_8') 
    fig, ax = plt.subplots(figsize=(10, 5))
    
    ax.plot(dates, precips, c='blue', linewidth=1)

    plt.title(f"Daily precipitation - 2018\n{city_name}", fontsize=20)
    plt.xlabel('', fontsize=16)
    fig.autofmt_xdate() # Поворачиваем даты по диагонали
    plt.ylabel("Precipitation (inches)", fontsize=16)
    plt.tick_params(axis='both', which='major', labelsize=14)
    
    plt.show()

print("График для Ситки...")
plot_precipitation('sitka_weather.csv', 'Sitka, AK')

print("График для Долины Смерти...")
plot_precipitation('death_valley.csv', 'Death Valley, CA')