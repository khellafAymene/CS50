#include "helpers.h"
#include <math.h>

// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            if (image[i][j].rgbtBlue == 0x00 && image[i][j].rgbtGreen == 0x00 &&
                image[i][j].rgbtRed == 0x00)
                break;
            if (image[i][j].rgbtBlue == 0xff && image[i][j].rgbtGreen == 0xff &&
                image[i][j].rgbtRed == 0xff)
                break;

            int test =
                round((image[i][j].rgbtBlue + image[i][j].rgbtGreen + image[i][j].rgbtRed) / 3.0);
            image[i][j].rgbtBlue = test;
            image[i][j].rgbtGreen = test;
            image[i][j].rgbtRed = test;
        }
    }
    return;
}

// Convert image to sepia
void sepia(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            int sepiaRed = round(.189 * image[i][j].rgbtBlue + .769 * image[i][j].rgbtGreen +
                                 .393 * image[i][j].rgbtRed);
            int sepiaGreen = round(.168 * image[i][j].rgbtBlue + .686 * image[i][j].rgbtGreen +
                                   .349 * image[i][j].rgbtRed);
            int sepiaBlue = round(.131 * image[i][j].rgbtBlue + .534 * image[i][j].rgbtGreen +
                                  .272 * image[i][j].rgbtRed);
            if (sepiaRed > 255)
                sepiaRed = 255;
            if (sepiaGreen > 255)
                sepiaGreen = 255;
            image[i][j].rgbtBlue = sepiaBlue;
            image[i][j].rgbtGreen = sepiaGreen;
            image[i][j].rgbtRed = sepiaRed;
        }
    }
    return;
}

// Reflect image horizontally
void reflect(int height, int width, RGBTRIPLE image[height][width])
{
    int tempBlue, tempGreen, tempRed;
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width / 2; j++)
        {
            tempBlue = image[i][j].rgbtBlue;
            tempGreen = image[i][j].rgbtGreen;
            tempRed = image[i][j].rgbtRed;

            image[i][j].rgbtBlue = image[i][width - 1 - j].rgbtBlue;
            image[i][j].rgbtGreen = image[i][width - 1 - j].rgbtGreen;
            image[i][j].rgbtRed = image[i][width - 1 - j].rgbtRed;

            image[i][width - 1 - j].rgbtBlue = tempBlue;
            image[i][width - 1 - j].rgbtGreen = tempGreen;
            image[i][width - 1 - j].rgbtRed = tempRed;
        }
    }
    return;
}

// Blur image
void blur(int height, int width, RGBTRIPLE image[height][width])
{

    RGBTRIPLE imagee[height][width];
    int new_i, new_j, new_h, new_w;
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            int SBlue = 0, SGreen = 0, SRed = 0;
            float count = 0;
            if ((i - 1) < 0)
                new_i = 0;
            else
                new_i = i - 1;

            if ((j - 1) < 0)
                new_j = 0;
            else
                new_j = j - 1;

            if ((i + 1) > height - 1)
                new_h = height - 1;
            else
                new_h = i + 1;

            if ((j + 1) > width - 1)
                new_w = width - 1;

            else
                new_w = j + 1;
            for (int a = new_i; a <= new_h; a++)
            {
                for (int b = new_j; b <= new_w; b++)
                {
                    SBlue = SBlue + image[a][b].rgbtBlue;
                    SGreen = SGreen + image[a][b].rgbtGreen;
                    SRed = SRed + image[a][b].rgbtRed;
                    count++;
                }
            }
            imagee[i][j].rgbtBlue = round(SBlue / count);
            imagee[i][j].rgbtGreen = round(SGreen / count);
            imagee[i][j].rgbtRed = round(SRed / count);
        }
    }

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            image[i][j].rgbtBlue = imagee[i][j].rgbtBlue;
            image[i][j].rgbtGreen = imagee[i][j].rgbtGreen;
            image[i][j].rgbtRed = imagee[i][j].rgbtRed;
        }
    }

    return;
}
