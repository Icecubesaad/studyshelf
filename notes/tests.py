from django.test import TestCase

class NotesApiTests(TestCase):
    def test_health_and_notes_crud(self):
        self.assertEqual(self.client.get("/health").json()["status"], "ok")
        bad = self.client.post("/api/notes", data="{bad", content_type="application/json")
        self.assertEqual(bad.status_code, 400)
        invalid = self.client.post("/api/notes", data={"title": " ", "content": "body"}, content_type="application/json")
        self.assertEqual(invalid.status_code, 422)
        created = self.client.post("/api/notes", data={"title": "Biology", "content": "Cell structure"}, content_type="application/json")
        self.assertEqual(created.status_code, 201)
        note_id = created.json()["id"]
        self.assertEqual(self.client.get(f"/api/notes/{note_id}").json()["title"], "Biology")
        self.assertEqual(len(self.client.get("/api/notes").json()), 1)
        updated = self.client.put(f"/api/notes/{note_id}", data={"title": "Biology review", "content": "Cell membranes"}, content_type="application/json")
        self.assertEqual(updated.json()["content"], "Cell membranes")
        self.assertEqual(self.client.delete(f"/api/notes/{note_id}").status_code, 204)
        self.assertEqual(self.client.get(f"/api/notes/{note_id}").status_code, 404)

    def test_html_view_and_form_validation(self):
        self.assertContains(self.client.get("/"), "StudyShelf")
        invalid = self.client.post("/notes/create", {"title": " ", "content": "x"})
        self.assertEqual(invalid.status_code, 422)
        created = self.client.post("/notes/create", {"title": "History", "content": "The archive"})
        self.assertEqual(created.status_code, 302)
        self.assertContains(self.client.get("/"), "History")
