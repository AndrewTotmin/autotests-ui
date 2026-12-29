from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)

    page = browser.new_page()
    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login",
        wait_until='networkidle' # Ждем полной загрузки страницы
    )

    page.evaluate(
        '''
        const title = document.getElementById("authentication-ui-course-title-text")
        title.textContent = "New Text"
        '''
    )

    #Передача аргументов через анонимную функцию
    '''
    new_text = 'Another text'
    page.evaluate(
    """
    (text) => { // Принимаем аргумент в JS функции
        const title = document.getElementById('authentication-ui-course-title-text');
        // Добавляем проверку существования title
        if (title) {
        title.textContent = text;
        }
    }
    """,
    new_text  # Передаём аргумент из Python
    )
    '''
    #Альтернативный способ передачи аргумента (не рекомендуется)
    '''
    next_text = 'Another Text'
    page.evaluate(
        f"""
    const title = document.getElementById('authentication-ui-course-title-text');
    title.textContent = '{next_text}';
    """
    )
    '''
    #  Более чистая альтернатива в Playwright
    '''
    Если вам не принципиально менять текст именно через evaluate(), в Playwright для таких задач лучше использовать встроенный метод локаторов locator.evaluate():
    python
    page.locator('#authentication-ui-course-title-text').evaluate(
        '(el, text) => el.textContent = text',
        new_text
    )
    '''

    page.wait_for_timeout(3000)