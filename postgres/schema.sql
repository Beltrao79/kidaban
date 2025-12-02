-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Create sample table
CREATE TABLE public.items (
	id serial4 NOT NULL,
	title varchar(255) NOT NULL,
    content varchar(2000) NULL,
	file_data jsonb NULL,
	embedding public.vector NULL,
	CONSTRAINT items_pkey PRIMARY KEY (id)
);