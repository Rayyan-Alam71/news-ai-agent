from agents.index import agent_team
from agno.utils.pprint import pprint_run_response
from mail_sent import send_mail
import markdown

query = "Generate a complete global news digest for today with categorized insights and related stories."
# agent_team.print_response(query, stream=True)

def start_agent():
    try:
        response = agent_team.run(query)

        html_content  = markdown.markdown(response.content)

        print(response.content)

        print("="*100)

        print(html_content)

        send_mail(html_content)
        
    except Exception as e:
        print("Some error occurred : \n" + e)


start_agent()


