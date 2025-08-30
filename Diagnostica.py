using System;

public class HelloWorld
{
    public static void Main(string[] args)
    {
        Console.WriteLine("TIENDA DE JUGOS");
        Console.WriteLine("1. Jugo de Naranja");
        Console.WriteLine("2. Jugo de Fresas");
        Console.WriteLine("3. Jugo de Lúcuma");
        Console.WriteLine("4. Jugo de Papaya");
        Console.WriteLine("5. Jugo Surtido");
        Console.WriteLine("6. Jugo de Piña");
        Console.Write("Elige su sabor deseado: ");
        int producto = int.Parse(Console.ReadLine());
        Console.Write("Elige el tamaño (L = Large, M = Medium, S = Small): ");
        char tam = Char.ToUpper(Console.ReadLine()[0]);

        double P_base = 0.0;

        switch (producto)
        {
            case 1: 
                if (tam == 'L') P_base = 15.50;
                else if (tam == 'M') P_base = 12.00;
                else if (tam == 'S') P_base = 10.50;
                break;
            case 2: 
                if (tam == 'L') P_base = 17.00;
                else if (tam == 'M') P_base = 13.70;
                else if (tam == 'S') P_base = 11.50;
                break;
            case 3: 
                if (tam == 'L') P_base = 20.50;
                else if (tam == 'M') P_base = 14.20;
                else if (tam == 'S') P_base = 9.70;
                break;
            case 4: 
                if (tam == 'L') P_base = 10.00;
                else if (tam == 'M') P_base = 8.50;
                else if (tam == 'S') P_base = 6.50;
                break;
            case 5: 
                if (tam == 'L') P_base = 20.00;
                else if (tam == 'M') P_base = 17.00;
                else if (tam == 'S') P_base = 15.00;
                break;
            case 6: 
                if (tam == 'L') P_base = 11.50;
                else if (tam == 'M') P_base = 9.40;
                else if (tam == 'S') P_base = 7.20;
                break;
        }

        Console.Write("Forma de pago (E = Efectivo, T = Tarjeta): ");
        char pago = Char.ToUpper(Console.ReadLine()[0]);

        double total, diferencia;
        string Dif_F;
        if (pago == 'E')
        {
            diferencia = (P_base * 0.08);
            total = P_base - (P_base * 0.08);
            Dif_F = ("descuento es de S/" + diferencia);
        }
        else if (pago == 'T')
        {
            diferencia = (P_base * 0.07);
            total = P_base + (P_base * 0.07);
            Dif_F = ("aumento es de S/" + diferencia);
        }
        else
        {
            Console.WriteLine("Método de pago no válido");
            return;
        }

        Console.WriteLine("P_base: S/ " + P_base);
        Console.WriteLine("Tu " + Dif_F);
        Console.WriteLine("Total a pagar: S/" + total);
    }
}