import zipfile
import xml.etree.ElementTree as ET

def extract_docx_text(docx_path, output_path):
    with zipfile.ZipFile(docx_path) as z:
        xml_content = z.read('word/document.xml')
    
    tree = ET.fromstring(xml_content)
    texts = []
    
    for node in tree.iter():
        if node.tag.endswith('}p'):  # paragraph
            p_text = []
            for t_node in node.iter():
                if t_node.tag.endswith('}t') and t_node.text:
                    p_text.append(t_node.text)
            if p_text:
                texts.append(''.join(p_text))
                
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(texts))

extract_docx_text(r'<HOME>\Downloads\SDLC\CLIENT_DEMO_GUIDE_FINAL.docx', 'demo_guide_text.txt')
