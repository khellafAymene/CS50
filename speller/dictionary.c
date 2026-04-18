// Implements a dictionary's functionality
#include "dictionary.h"
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

// Represents a node in a hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
} node;

// TODO: Choose number of buckets in hash table
const unsigned int N = 26;

// Hash table
node *table[N];
int count = 0;

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    // TODO
    int j = hash(word);
    node *test = table[j];
    do
    {
        if (strcasecmp(word, test->word) == 0)
        {
            return true;
        }
        test = test->next;
    }
    while (test != NULL);
    return false;
}

// Hashes word to a number
unsigned int hash(const char *word)
{
    /*
    // TODO: Improve this hash function
    unsigned int hash_value = 0;

    for (int i = 0; word[i] != '\0'; i++)
    {
        hash_value += word[i];
    }

    return hash_value % 25;*/
    return toupper(word[0]) - 'A';
}

// Loads dictionary into memory, returning true if successful, else false
bool load(const char *dictionary)
{
    // TODO
    FILE *file = fopen(dictionary, "r");
    if (file == NULL)
    {
        return false;
    }
    char word[LENGTH + 1];
    int i;
    while (fscanf(file, "%s", word) != EOF)
    {
        i = hash(word);
        node *w = malloc(sizeof(node));
        if (w == NULL)
        {
            fclose(file);
            return false;
        }
        strcpy(w->word, word);
        w->next = NULL;
        if (table[i] == NULL)
        {
            table[i] = w;
            count++;
        }
        else
        {
            w->next = table[i];
            table[i] = w;
            count++;
        }
    }
    fclose(file);
    return true;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
    // TODO
    return count;
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    // TODO
    node *n;
    node *temp;
    for (int i = 0; i < 26; i++)
    {
        n = table[i];
        while (n != NULL)
        {
            temp = n;
            n = n->next;
            free(temp);
        }
        free(n);
    }
    return true;
}
