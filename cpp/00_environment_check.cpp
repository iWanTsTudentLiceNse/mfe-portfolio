// Environment check only; this is not a completed learning assignment.
#include <iostream>

int main() {
    const double purchase_price = 100.0;
    const double current_price = 105.0;
    const double simple_return = (current_price - purchase_price) / purchase_price;
    std::cout << "C++ ready | Return: " << simple_return * 100.0 << "%\n";
    return 0;
}
