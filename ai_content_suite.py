"""
---------------------------------------------------------
SkillsQuark Internship – Task 2
AI-Driven Content Suite

Description:
This Python project demonstrates an AI-powered content
generation system designed to integrate with the OpenAI API.

The application generates:
1. Marketing Blogs
2. SEO-Optimized Product Descriptions
3. Social Media Post Variants

Author: Alisha Zahoor
SkillsQuark Generative AI & Prompt Engineering Internship
---------------------------------------------------------
"""

from openai import OpenAI
from dotenv import load_dotenv
import os

# =====================================================
# Load Environment Variables
# =====================================================

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=API_KEY)

# =====================================================
# Marketing Blog Generator
# =====================================================

def generate_marketing_blog(topic):

    prompt = f"""
    Write a professional marketing blog about {topic}.

    Requirements:
    - Around 300 words
    - Engaging introduction
    - Informative content
    - Persuasive conclusion
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text


# =====================================================
# SEO Product Description Generator
# =====================================================

def generate_seo_description(product):

    prompt = f"""
    Create an SEO-optimized product description for:

    {product}

    Requirements:
    - Naturally include SEO keywords
    - Professional tone
    - Highlight product benefits
    - End with a strong Call-to-Action
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text


# =====================================================
# Social Media Posts Generator
# =====================================================

def generate_social_posts(product):

    prompt = f"""
    Generate three different social media captions for:

    {product}

    Requirements:
    - One Instagram caption
    - One Facebook caption
    - One LinkedIn caption
    - Include relevant hashtags
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text


# =====================================================
# Main Program
# =====================================================

def main():

    print("=" * 60)
    print("        AI-Driven Content Suite")
    print("=" * 60)

    topic = input("\nEnter a topic or product: ")

    try:

        print("\nGenerating Marketing Blog...\n")
        print(generate_marketing_blog(topic))

        print("\n" + "=" * 60)

        print("\nGenerating SEO Product Description...\n")
        print(generate_seo_description(topic))

        print("\n" + "=" * 60)

        print("\nGenerating Social Media Posts...\n")
        print(generate_social_posts(topic))

        print("\n" + "=" * 60)
        print("Content generated successfully!")

    except Exception as error:

        print("\nAn error occurred while generating content.")
        print(error)


# =====================================================
# Program Entry Point
# =====================================================

if __name__ == "__main__":
    main()
