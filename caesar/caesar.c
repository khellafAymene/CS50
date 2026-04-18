#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int chcke_num(string text);
int main(int argc, string argv[])
{
    if (argc == 2 && chcke_num(argv[1]) != 0)
    {
        string text = get_string("plaintext:  ");
        int x, key = atoi(argv[1]) % 26;

        for (int i = 0; i < strlen(text); i++)
        {
            if (isalpha(text[i]))
            {
                x = (int) text[i] + key;
                if (isupper(text[i]))
                {
                    if (x >= 65 && x <= 90)
                        text[i] = x;
                    else
                        text[i] = x - 26;
                }
                else
                {
                    if (x >= 97 && x <= 122)
                        text[i] = x;
                    else
                        text[i] = x - 26;
                }
            }
        }
        printf("ciphertext: %s\n", text);
    }
    else
    {
        printf("Usage: ./caesar key\n");
        return 1;
    }
}
int chcke_num(string text)
{
    if (atoi(text) != 0)
    {
        for (int i = 0; i < strlen(text); i++)
        {
            if (isalpha(text[i]))
            {
                printf("1\n");
                return 0;
            }
        }
        return 1;
    }
    return 0;
}