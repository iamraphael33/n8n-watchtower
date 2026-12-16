CREATE TABLE IF NOT EXISTS fila (
 id text PRIMARY KEY, dados jsonb NOT NULL,
 recebido timestamptz DEFAULT now(), reserva timestamptz, tentativas int DEFAULT 0,
 estado text DEFAULT 'pendente', resultado jsonb
);
INSERT INTO fila(id,dados) VALUES
('demo-00','{"nome": "Sincronização ERP", "valores": [100, 1]}'),
('demo-01','{"nome": "Importação CSV", "valores": [50, 4]}'),
('demo-02','{"nome": "Triagem", "valores": [20, 6]}'),
('demo-03','{"nome": "Integração sem tráfego", "valores": [0, 0]}') ON CONFLICT DO NOTHING;
