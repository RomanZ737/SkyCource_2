from src.api_connect import APIAdapter
from src.file_interact import JSONConnector
from src.plane_data import PlaneInfo
from src.utils import filter_planes_by_country, sort_by_speed, sort_by_altitude, planes_to_list, user_dialog


def user_interaction():
    """
        Отвечает за основную логику программы.
        Связывает функциональности между собой.
        """
    print("Привет! Добро пожаловать в программу работы с полётными даннами")
    print("Выберите пункт: ")
    while True:
        print("1. Поиск актуальных данных самолётов по заданной стране")
        print("2. Поиск данных по самолётам в архиве")
        print("3. Выйти из программы")
        choice = input("Пользователь: ")
        if choice == "1":
            user_data = user_dialog(1)
            country = user_data['country']
            filter_countries = user_data['filter_countries']
            user_sort_condition = user_data['user_sort_condition']
            top_n = user_data['top_n']

            api_request = APIAdapter()
            planes_json = api_request.get_planes(country)
            aeroplanes = PlaneInfo.add_planes(planes_json)
            filtered_by_country = filter_planes_by_country(aeroplanes, filter_countries)
            if user_sort_condition == 1:
                sorted_by_user_condition = sort_by_speed(filtered_by_country)
            else:
                sorted_by_user_condition = sort_by_altitude(filtered_by_country)

            if len(sorted_by_user_condition) > 0:
                if top_n > len(sorted_by_user_condition):
                    top_n = len(sorted_by_user_condition)
                for plane in sorted_by_user_condition[:top_n]:
                    print(plane)

                save_to_file_choice = input('Сохранить результаты в файл Да/Нет? ')

                if save_to_file_choice == 'Да':
                    file_name = input('Введите имя файла в формате "file_name.json": ')
                    if file_name:
                        json_connector = JSONConnector(file_name)
                    else:
                        json_connector = JSONConnector()
                    json_connector.add_data(planes_to_list(sorted_by_user_condition[:top_n]))
                    print('Данные сохранены в файл')
                    break
                else:
                    break
            else:
                print('Самолётов, удовлетворяющих выбранным Вами данным не найдено')
                break

        elif choice == "2":
            print("Введите имя файла архива в формате my_file.json (по умолчанию будет использовано имя data_file.json): ")
            user_file_name = input('Имя файла: ')
            if user_file_name:
                json_connector = JSONConnector(user_file_name)
            else:
                json_connector = JSONConnector()
            user_data = user_dialog(2)
            filter_countries = user_data['filter_countries']
            user_sort_condition = user_data['user_sort_condition']
            top_n = user_data['top_n']
            aeroplanes = json_connector.search()
            filtered_by_country = filter_planes_by_country(aeroplanes, filter_countries)
            if user_sort_condition == 1:
                sorted_by_user_condition = sort_by_speed(filtered_by_country)
            else:
                sorted_by_user_condition = sort_by_altitude(filtered_by_country)
            if len(sorted_by_user_condition) > 0:
                if top_n > len(sorted_by_user_condition):
                    top_n = len(sorted_by_user_condition)

            sorted_data = sorted_by_user_condition[:top_n]
            if len(sorted_data) > 0:
                for plane in  sorted_data:
                    print(plane)
                del_data_option = input('Вы хотите удалить данные из архива Да/Нет? ')

                if del_data_option == 'Да':
                    call_sign_to_del = input('Введите позывной самолёта, '
                                             'который необходимо удалить (ex. NOZ1862): ')
                    json_connector.del_data(sorted_data, call_sign_to_del)
                    break
                else:
                    break

            else:
                print('Данные в архиве не найдены')
                break


        elif choice == "3":
            break
        else:
            print("Вы не выбрали действие")

if __name__ == '__main__':
    user_interaction()



