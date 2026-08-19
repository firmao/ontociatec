import tempfile
import os
import rdflib
from rdflib import Graph, URIRef, Literal, Namespace
from rdflib.namespace import RDF, RDFS, OWL, XSD, FOAF, DCTERMS, PROV
from pyvis.network import Network

def build_ciatec_ontology():
    g = Graph()
    CIATEC = Namespace("http://www.ciatec.org/ontology/rehab#")
    BFO = Namespace("http://purl.obolibrary.org/obo/bfo.owl#")
    
    g.bind("ciatec", CIATEC)
    g.bind("prov", PROV)
    g.bind("foaf", FOAF)
    g.bind("dcterms", DCTERMS)
    g.bind("bfo", BFO)
    
    # Classes
    g.add((CIATEC.Participant, RDF.type, OWL.Class))
    g.add((CIATEC.Participant, RDFS.subClassOf, FOAF.Person))
    g.add((CIATEC.Participant, RDFS.label, Literal("Participant", lang="en")))
    
    g.add((CIATEC.GameplayAttempt, RDF.type, OWL.Class))
    g.add((CIATEC.GameplayAttempt, RDFS.subClassOf, PROV.Activity))
    g.add((CIATEC.GameplayAttempt, RDFS.label, Literal("GameplayAttempt", lang="en")))
    
    g.add((CIATEC.DigitalTwinState, RDF.type, OWL.Class))
    g.add((CIATEC.DigitalTwinState, RDFS.label, Literal("DigitalTwinState", lang="en")))
    
    # Propriedades
    g.add((CIATEC.hasGMFCSLevel, RDF.type, OWL.DatatypeProperty))
    g.add((CIATEC.hasGMFCSLevel, RDFS.domain, CIATEC.Participant))
    g.add((CIATEC.hasGMFCSLevel, RDFS.range, XSD.integer))
    
    g.add((CIATEC.ballHoldingTime, RDF.type, OWL.DatatypeProperty))
    g.add((CIATEC.ballHoldingTime, RDFS.domain, CIATEC.GameplayAttempt))
    g.add((CIATEC.ballHoldingTime, RDFS.range, XSD.float))
    
    g.add((CIATEC.opponentSpeed, RDF.type, OWL.DatatypeProperty))
    g.add((CIATEC.opponentSpeed, RDFS.domain, CIATEC.GameplayAttempt))
    g.add((CIATEC.opponentSpeed, RDFS.range, XSD.float))
    
    g.add((CIATEC.hasShotSuccess, RDF.type, OWL.DatatypeProperty))
    g.add((CIATEC.hasShotSuccess, RDFS.domain, CIATEC.GameplayAttempt))
    g.add((CIATEC.hasShotSuccess, RDFS.range, XSD.boolean))
    
    # Instâncias
    p1 = URIRef(CIATEC + "Participant_001")
    g.add((p1, RDF.type, CIATEC.Participant))
    g.add((p1, CIATEC.hasGMFCSLevel, Literal(2, datatype=XSD.integer)))
    g.add((p1, FOAF.age, Literal(14, datatype=XSD.integer)))
    
    att1 = URIRef(CIATEC + "Attempt_10691")
    g.add((att1, RDF.type, CIATEC.GameplayAttempt))
    g.add((att1, PROV.wasAssociatedWith, p1))
    g.add((att1, CIATEC.ballHoldingTime, Literal(1.42, datatype=XSD.float)))
    g.add((att1, CIATEC.opponentSpeed, Literal(2.5, datatype=XSD.float)))
    g.add((att1, CIATEC.hasShotSuccess, Literal(True, datatype=XSD.boolean)))
    
    dt1 = URIRef(CIATEC + "DigitalTwin_001")
    g.add((dt1, RDF.type, CIATEC.DigitalTwinState))
    g.add((dt1, PROV.wasDerivedFrom, att1))
    
    return g

def render_pyvis_graph(rdf_graph):
    net = Network(height="550px", width="100%", bgcolor="#0e1117", font_color="#ffffff", directed=True)
    net.set_options("""
    var options = {
      "physics": { "barnesHut": { "gravitationalConstant": -3000, "centralGravity": 0.3, "springLength": 120 } },
      "edges": {
        "arrows": { "to": { "enabled": true, "scaleFactor": 0.7 } },
        "font": { "size": 11, "align": "middle", "color": "#888888" },
        "color": { "color": "#00d4b1", "highlight": "#ff4b4b" },
        "smooth": { "type": "continuous" }
      }
    }
    """)

    for s, p, o in rdf_graph:
        s_label = s.split("#")[-1] if "#" in str(s) else str(s).split("/")[-1]
        p_label = p.split("#")[-1] if "#" in str(p) else str(p).split("/")[-1]
        o_label = o.split("#")[-1] if "#" in str(o) else str(o).split("/")[-1]

        s_color = "#00d4b1" if "Participant" in str(s) else ("#ff4b4b" if "Attempt" in str(s) else "#4da6ff")
        o_color = "#00d4b1" if "Participant" in str(o) else ("#ff4b4b" if "Attempt" in str(o) else ("#e0e0e0" if isinstance(o, Literal) else "#4da6ff"))

        net.add_node(str(s), label=s_label, title=str(s), color=s_color)
        net.add_node(str(o), label=o_label, title=str(o), color=o_color)
        net.add_edge(str(s), str(o), label=p_label)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".html") as tmp_file:
        net.write_html(tmp_file.name)
        tmp_path = tmp_file.name

    with open(tmp_path, 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    os.remove(tmp_path)
    return html_content