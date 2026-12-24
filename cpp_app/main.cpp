#include <iostream>
#include "include/config.hpp"

int main() {
    std::cout << taskflow::get_banner() << std::endl;
    std::cout << "Проверка приоритета 3 (HIGH): " 
              << (taskflow::is_valid_priority(3) ? "valid" : "invalid") << std::endl;
    std::cout << "Проверка приоритета 99: " 
              << (taskflow::is_valid_priority(99) ? "valid" : "invalid") << std::endl;
    return 0;
}
