#include <cs50.h>
#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
string trim(string text);
float count_Letters(string text);
float count_Words(string text);
float count_Sentences(string text);
int main(void)
{
    string text = get_string("text :");
    text = trim(text);
    float L, S;
    L = 100 * count_Letters(text) / count_Words(text);
    S = 100 * count_Sentences(text) / count_Words(text);
    float index = 0.0588 * L - 0.296 * S - 15.8;
    index = round(index);
    if (index <= 1)
        printf("Before Grade 1\n");
    else if (index >= 16)
        printf("Grade 16+\n");
    else
        printf("Grade %i\n", (int) index);
}
string trim(string text)
{
    int start = 0, end = strlen(text) - 1;
    while (isspace(text[start]))
    {

        start++;
    }
    while (isspace(text[end]))
    {

        end--;
    }
    int length = end - start + 1;
    memmove(text, text + start, length);
    text[length] = '\0';
    return text;
}

float count_Letters(string text)
{
    int count_L = 0;
    for (int i = 0; i < strlen(text); i++)
    {
        if (isalpha(text[i]))
            count_L += 1;
    }
    return (float) count_L;
}
float count_Words(string text)
{
    int count_W = 0, j, test = 0;
    for (int i = 0; i < strlen(text); i++)
    {
        if (isspace(text[i]))
        {
            j = i - 1;
            do
            {
                if (isalpha(text[j]))
                {
                    count_W += 1;
                    break;
                }
                if (isspace(text[j]))
                    test = 1;
                j--;
            }
            while (test != 1);
        }
    }
    j = strlen(text) - 1;
    test = 0;
    do
    {
        if (isalpha(text[j]))
        {
            count_W += 1;
            break;
        }

        if (isspace(text[j]))
            test = 1;
        j--;
    }
    while (test != 1);
    return (float) count_W;
}

float count_Sentences(string text)
{
    int count_S = 0, test = 0, j;
    for (int i = 0; i < strlen(text); i++)
    {
        if (text[i] == '.' || text[i] == '?' || text[i] == '!')
        {
            j = i - 1;
            do
            {
                if (isalpha(text[j]))
                {
                    count_S += 1;
                    break;
                }
                if (text[i] == '.' || text[i] == '?' || text[i] == '!')
                    test = 1;
                j--;
            }
            while (test != 1);
        }
    }
    return (float) count_S;
}
