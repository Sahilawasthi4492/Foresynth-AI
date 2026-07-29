def get_creator_profile():
    print('=' * 40)
    print('       Trendspark AI')
    print('*' * 40)
    name = input('Enter your name: ')
    platforms={
        '1': 'Instagram',
        '2': 'YouTube', 
        '3': 'LinkedIn',
        '4': 'X'
    }

    print('\n Choose your platform:')
    for key, value in platforms.items():
        print(f"{key}. {value}")
    platform_choice = input('Enter the number of your platform: ')
    platform = platforms.get(platform_choice, 'Unknown')

    categories={
        '1': 'AI Tools',
        '2': 'Food',
        '3': 'Travel',
        '4': 'Fitness',
        '5': 'Fashion',
        '6': 'Gaming',
        '7': 'Education',
        '8': 'Health',
        '9': 'Finance',
        '11':'Education',
    }
    
    print('\n Choose your category:')
    for key, value in categories.items():
        print(f"{key}. {value}")
    category_choice = input('Enter the number of your category: ')
    category = categories.get(category_choice, 'Unknown')

    audiences={
        '1': 'Students',
        '2': 'Professionals',
        '3': 'Entrepreneurs',
        '4': 'Content Creators',
        '5': 'working professionals', 
    }


    print('\n Choose your audience:')
    for key, value in audiences.items():
        print(f"{key}. {value}")
    audience_choice = input('Enter the number of your audience: ')
    audience = audiences.get(audience_choice, 'Unknown')

    style={
        '1': "Educational",
        '2': 'funny',
        '3': 'storytelling',
        '4': 'motivational',
        '5': 'News',
        '6': 'Informative'
    }

    print('\n Choose your content style:')
    for key, value in style.items():
        print(f"{key}. {value}")
    style_choice = input('Enter the number of your content style: ')
    content_style = style.get(style_choice, 'Unknown')

    return {
        'name': name,
        'platform': platform,
        'category': category,
        'audience': audience,
        'content_style': content_style
    }
if __name__ == "__main__":
    get_creator_profile()
