#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
typedef uint8_t BYTE;
int main(int argc, char *argv[])
{
    if (argc != 2)
    {
        printf("Usage: ./recover IMAGE\n");
    }

    FILE *file = fopen(argv[1], "r");
    if (file == NULL)
    {
        return 1;
    }
    BYTE data[512];
    int count = 0;
    FILE *img = NULL;
    char imgname[8];
    while (fread(data, 1, 512, file) == 512)
    {
        if (data[0] == 0xff && data[1] == 0xd8 && data[2] == 0xff && (data[3] & 0xf0) == 0xe0)
        {
            if (img != NULL)
            {
                fclose(img);
            }
            sprintf(imgname, "%03d.jpg", count);
            count++;
            img = fopen(imgname, "w");
        }
        if (img != NULL)
        {
            fwrite(data, 1, 512, img);
        }
    }
    fclose(file);
    if (img != NULL)
    {
        fclose(img);
    }
    return 0;
}
