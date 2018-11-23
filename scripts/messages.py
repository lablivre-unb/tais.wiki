import subprocess 
import datetime
import argparse

"""
Example of usage:
python scripts/messages.py -bp '../rouana/' -mp 'Mensagens-da-Taís.md'
"""
parser = argparse.ArgumentParser()

parser.add_argument(
    '--bot_path', '-bp', type=str, default='bot/',
    help='Taís directory path (default: bot/)'
)

parser.add_argument(
    '--messages_path', '-mp', type=str, default='../Mensagens-da-Taís.md',
    help='Mensagens-da-Taís.md file path (default: ../Mensagens-da-Taís.md'
)

def get_domain_data(path=None):
    data={}
    path += 'bot/domain.yml'
    with open(path, "r") as domainFile:
        lines = domainFile.readlines()
        for i in range(len(lines)):
            if 'templates:' in lines[i]:
                i+=1
                while(i < len(lines)):
                    utter=''
                    templates=[]
                    if 'utter_' in lines[i]:
                        utter=lines[i].split('utter_')[1].split(':')[0]
                        i+=1
                        if i < len(lines) and 'text:' in lines[i]:
                            i+=1
                        tmp=''
                        while(i< len(lines) and 'utter_' not in lines[i]):
                            if 'text:' in lines[i] or '#TODO' in lines[i]:
                                i+=1
                            if 'utter_' in lines[i]:
                                break
                            tmp += lines[i]
                            i+=1
                        templates.append(tmp)
                        data[utter]=templates
    return data

def insert_messages(new_file=None, domain_data=None):
    if new_file != None and domain_data != None:
        new_file.append('\n')
        new_file.append('Segue todas as mensagens que a Taís é capaz de enviar. As mensagens estão classificadas por tópicos.\n')
        new_file.append('\n')
        new_file.append('# Curiosidades\n')
        new_file.append('\n')
        new_file.append('### Mensagens\n')
        for i in range(len(domain_data)):
            item = domain_data[list(domain_data.keys())[i]][0]
            key = list(domain_data.keys())[i]
            if item != '' and item != '\n':
                new_file.append('**Título:** '+key.replace('_', ' ').capitalize()+'\n')
                new_file.append('\n')
                new_file.append('**Mensagem:** \n')
                new_file.append('\n```\n'+item.strip()+'\n```\n')
                new_file.append('\n---\n')
    return new_file

def update_messages(path=None, tag_version=None, now=None, domain_data=None):
    new_file=[]
    with open(path, 'r') as report:
        lines = report.readlines()
        for i in range(len(lines)):
            # Update 
            if len(lines[i].split('|')) == 4:
                while len(lines[i].split('|')) == 4:
                    i+=1
                new_file = lines[:i] + ['|'+now+'|'+tag_version+'|\n']
                break

    new_file = insert_messages(new_file, domain_data)

    with open(path, 'w') as new:
        new.writelines(new_file)

def get_tag_version(bot_path=None):
    bot_path += '.git'
    return subprocess.run(['git', '--git-dir', bot_path, 'tag', '-l', '--sort=-v:refname'], stdout=subprocess.PIPE).stdout.decode('utf-8').split('\n')[0]

def get_date():
    now = datetime.datetime.now()
    return str(now.day)+'/'+str(now.month)+'/'+str(now.year)

if __name__ == '__main__':
    bot_path=parser.parse_args().bot_path
    messages_path=parser.parse_args().messages_path
    update_messages(messages_path, get_tag_version(bot_path), get_date(), get_domain_data(bot_path))
