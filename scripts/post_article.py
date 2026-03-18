#!/usr/bin/env python3
"""
Xiaohongshu Article Poster
Automates posting articles to Xiaohongshu via browser automation
"""

import argparse
import json
import sys

def create_article_template(title, content_sections, hashtags=None):
    """
    Create a formatted article for Xiaohongshu
    
    Args:
        title: Article title (max 64 chars)
        content_sections: List of sections with emoji headers
        hashtags: List of hashtag strings (without #)
    
    Returns:
        Formatted article content
    """
    article = []
    
    # Add sections
    for section in content_sections:
        article.append(section)
        article.append("")
    
    # Add hashtags
    if hashtags:
        hashtag_line = " ".join([f"#{tag}" for tag in hashtags])
        article.append(hashtag_line)
    
    return "\n".join(article)

def validate_title(title):
    """Validate title length (max 64 chars for Xiaohongshu)"""
    if len(title) > 64:
        return False, f"Title too long: {len(title)}/64 characters"
    return True, "OK"

def main():
    parser = argparse.ArgumentParser(description='Xiaohongshu Article Poster')
    parser.add_argument('--title', required=True, help='Article title')
    parser.add_argument('--content', required=True, help='Article content file path')
    parser.add_argument('--description', help='Article description')
    parser.add_argument('--hashtags', help='Comma-separated hashtags')
    parser.add_argument('--template', default='清晰明朗', 
                       choices=['清晰明朗', '简约基础', '黑白极简', '轻感明快', '黄昏手稿'],
                       help='Cover template style')
    
    args = parser.parse_args()
    
    # Validate title
    valid, msg = validate_title(args.title)
    if not valid:
        print(f"Error: {msg}", file=sys.stderr)
        sys.exit(1)
    
    # Read content
    try:
        with open(args.content, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: Content file not found: {args.content}", file=sys.stderr)
        sys.exit(1)
    
    # Parse hashtags
    hashtags = []
    if args.hashtags:
        hashtags = [tag.strip() for tag in args.hashtags.split(',')]
    
    # Output article data as JSON
    article_data = {
        'title': args.title,
        'content': content,
        'description': args.description or '',
        'hashtags': hashtags,
        'template': args.template
    }
    
    print(json.dumps(article_data, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
